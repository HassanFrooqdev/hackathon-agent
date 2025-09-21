from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from openai import AsyncOpenAI

from backend.db import get_threads_collection, get_messages_collection
from backend.dependencies import get_current_active_user, get_pii_redaction_status
from backend.models import Message, MessageRole, Thread, User, PyObjectId
from backend.schemas import ChatRequest, ChatResponse, MessageResponse, ThreadResponse
from backend.crud import create_thread, get_thread_by_id, get_threads_by_user, create_message, get_messages_by_thread
from backend.pii_redaction import redact_pii_simple
from backend.settings import settings
from backend.telemetry import logger

router = APIRouter()

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

@router.post("/", response_model=ChatResponse, summary="Send a chat message")
async def send_chat_message(
    chat_request: ChatRequest,
    current_user: User = Depends(get_current_active_user),
    threads_collection = Depends(get_threads_collection),
    messages_collection = Depends(get_messages_collection),
    pii_redaction_enabled: bool = Depends(get_pii_redaction_status)
):
    thread_id = chat_request.thread_id

    # Create a new thread if one is not provided
    if not thread_id:
        new_thread = Thread(user_id=current_user.id, title=chat_request.message[:50])
        thread = await create_thread(threads_collection, new_thread)
        thread_id = thread.id
    else:
        thread = await get_thread_by_id(threads_collection, thread_id)
        if not thread or thread.user_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thread not found")

    # Redact PII from user message if enabled
    user_message_content = chat_request.message
    pii_redacted = False
    if pii_redaction_enabled:
        pii_response = redact_pii_simple(user_message_content)
        user_message_content = pii_response.text
        pii_redacted = bool(pii_response.entities)

    # Save user message
    user_message = Message(
        thread_id=thread_id,
        role=MessageRole.USER,
        content=user_message_content,
        pii_redacted=pii_redacted
    )
    await create_message(messages_collection, user_message)

    # Get conversation history
    history = await get_messages_by_thread(messages_collection, thread_id, limit=20) # Limit context window
    messages_for_llm = [{"role": msg.role.value, "content": msg.content} for msg in history]

    try:
        # Call OpenAI API
        response = await client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=messages_for_llm,
            temperature=0.7,
            max_tokens=1024,
        )

        assistant_response_content = response.choices[0].message.content

        # Save assistant message
        assistant_message = Message(
            thread_id=thread_id,
            role=MessageRole.ASSISTANT,
            content=assistant_response_content
        )
        saved_assistant_message = await create_message(messages_collection, assistant_message)

        logger.info(f"Chat message sent by user {current_user.id} in thread {thread_id}")

        return ChatResponse(
            thread_id=thread_id,
            message=MessageResponse.model_validate(saved_assistant_message),
            full_response=response.model_dump()
        )

    except Exception as e:
        logger.error(f"Error calling OpenAI for user {current_user.id} in thread {thread_id}: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error communicating with AI model")

@router.get("/threads", response_model=List[ThreadResponse], summary="Get all threads for the current user")
async def get_user_threads(
    current_user: User = Depends(get_current_active_user),
    threads_collection = Depends(get_threads_collection)
):
    threads = await get_threads_by_user(threads_collection, current_user.id)
    return [ThreadResponse.model_validate(t) for t in threads]

@router.get("/threads/{thread_id}", response_model=List[MessageResponse], summary="Get all messages in a thread")
async def get_thread_messages(
    thread_id: PyObjectId,
    current_user: User = Depends(get_current_active_user),
    threads_collection = Depends(get_threads_collection),
    messages_collection = Depends(get_messages_collection)
):
    thread = await get_thread_by_id(threads_collection, thread_id)
    if not thread or thread.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thread not found")
    
    messages = await get_messages_by_thread(messages_collection, thread_id)
    return [MessageResponse.model_validate(m) for m in messages]


