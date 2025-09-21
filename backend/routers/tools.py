from typing import List, Dict, Any

from fastapi import APIRouter, Depends, HTTPException, status
from openai import AsyncOpenAI

from backend.dependencies import get_current_staff_or_admin_user
from backend.models import User
from backend.schemas import ToolSchema, ToolExecutionRequest, ToolExecutionResponse
from backend.settings import settings
from backend.telemetry import logger

router = APIRouter()

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

# In a real application, these tools would be dynamically loaded or registered.
# For this example, we'll define a simple tool.

def get_student_info_tool():
    return {
        "type": "function",
        "function": {
            "name": "get_student_info",
            "description": "Retrieve information about a student using their student ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "student_id": {
                        "type": "string",
                        "description": "The unique identifier of the student."
                    }
                },
                "required": ["student_id"]
            }
        }
    }

async def execute_get_student_info(student_id: str) -> Dict[str, Any]:
    # This is a placeholder for actual student data retrieval logic.
    # In a real scenario, this would query the database.
    logger.info(f"Executing get_student_info for student_id: {student_id}")
    if student_id == "S12345678":
        return {
            "student_id": "S12345678",
            "first_name": "Alice",
            "last_name": "Smith",
            "major": "Computer Science",
            "department": "Engineering",
            "email": "alice.smith@example.edu",
            "enrollment_date": "2023-09-01"
        }
    else:
        return {"error": "Student not found"}

AVAILABLE_TOOLS = {
    "get_student_info": {
        "schema": get_student_info_tool(),
        "executor": execute_get_student_info
    }
}

@router.get("/available", response_model=List[ToolSchema], summary="Get available tools")
async def get_available_tools(
    current_user: User = Depends(get_current_staff_or_admin_user)
):
    return [ToolSchema(**tool["schema"]["function"]) for tool in AVAILABLE_TOOLS.values()]

@router.post("/execute", response_model=ToolExecutionResponse, summary="Execute a tool")
async def execute_tool(
    request: ToolExecutionRequest,
    current_user: User = Depends(get_current_staff_or_admin_user)
):
    tool_name = request.tool_name
    tool_args = request.tool_args

    if tool_name not in AVAILABLE_TOOLS:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Tool `{tool_name}` not found")

    try:
        executor = AVAILABLE_TOOLS[tool_name]["executor"]
        output = await executor(**tool_args)
        logger.info(f"Tool executed: {tool_name} by user {current_user.id} with args {tool_args} -> {output}")
        return ToolExecutionResponse(tool_name=tool_name, output=str(output))
    except Exception as e:
        logger.error(f"Error executing tool `{tool_name}` by user {current_user.id}: {e} (args: {tool_args})")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Error executing tool: {e}")


