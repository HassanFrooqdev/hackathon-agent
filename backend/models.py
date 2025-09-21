from datetime import datetime, date
from typing import List, Optional
from pydantic import BaseModel, Field, EmailStr, GetCoreSchemaHandler
from pydantic_core import core_schema
from enum import Enum

# --- Enums ---
class UserRole(str, Enum):
    ADMIN = "admin"
    STAFF = "staff"
    STUDENT = "student"

class ActivityType(str, Enum):
    LOGIN = "login"
    LOGOUT = "logout"
    QUERY = "query"
    DATA_ACCESS = "data_access"
    DATA_MODIFICATION = "data_modification"
    ERROR = "error"

class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"

# --- Base Models ---
class PyObjectId(str):
    """
    Custom type for MongoDB's ObjectId to be used with Pydantic.
    """
    @classmethod
    def __get_pydantic_core_schema__(
        cls, source_type: any, handler: GetCoreSchemaHandler
    ) -> core_schema.CoreSchema:
        return core_schema.no_info_plain_validator_function(cls.validate)

    @classmethod
    def validate(cls, v):
        if not isinstance(v, str):
            raise ValueError("PyObjectId must be a string")
        return cls(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema, handler):
        field_schema.update(type="string")
        return field_schema

class Timestamps(BaseModel):
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# --- Core Models ---
class User(Timestamps):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    email: EmailStr = Field(..., unique=True)
    hashed_password: str
    role: UserRole = UserRole.STUDENT
    is_active: bool = True

    class Config:
        populate_by_name = True
        json_encoders = {PyObjectId: str}

class Student(User):
    student_id: str = Field(..., unique=True)
    first_name: str
    last_name: str
    date_of_birth: date
    enrollment_date: date = Field(default_factory=date.today)
    major: str
    department: str
    contact_number: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None

class ActivityLog(Timestamps):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    user_id: PyObjectId
    activity_type: ActivityType
    description: str
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

    class Config:
        populate_by_name = True
        json_encoders = {PyObjectId: str}

class Thread(Timestamps):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    user_id: PyObjectId
    title: str
    tags: List[str] = []

    class Config:
        populate_by_name = True
        json_encoders = {PyObjectId: str}

class Message(Timestamps):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    thread_id: PyObjectId
    role: MessageRole
    content: str
    pii_redacted: bool = False

    class Config:
        populate_by_name = True
        json_encoders = {PyObjectId: str}

class AgentResponse(BaseModel):
    content: str
    tool_calls: Optional[List[dict]] = None
    function_call: Optional[dict] = None

class ToolOutput(BaseModel):
    tool_call_id: str
    output: str

class FunctionCall(BaseModel):
    name: str
    arguments: dict

class ToolCall(BaseModel):
    id: str
    function: FunctionCall

class AgentMessage(BaseModel):
    role: MessageRole
    content: Optional[str] = None
    tool_calls: Optional[List[ToolCall]] = None
    function_call: Optional[FunctionCall] = None
    tool_outputs: Optional[List[ToolOutput]] = None

class ChatCompletionRequest(BaseModel):
    model: str
    messages: List[AgentMessage]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = None
    top_p: Optional[float] = 1.0
    frequency_penalty: Optional[float] = 0.0
    presence_penalty: Optional[float] = 0.0
    stream: Optional[bool] = False
    tools: Optional[List[dict]] = None
    tool_choice: Optional[str] = "auto"

class ChatCompletionResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int = Field(default_factory=lambda: int(datetime.now().timestamp()))
    model: str
    choices: List[dict]
    usage: dict

class ChatCompletionChunk(BaseModel):
    id: str
    object: str = "chat.completion.chunk"
    created: int = Field(default_factory=lambda: int(datetime.now().timestamp()))
    model: str
    choices: List[dict]

class EmbeddingRequest(BaseModel):
    input: List[str]
    model: str = "text-embedding-ada-002"

class EmbeddingResponse(BaseModel):
    object: str = "list"
    data: List[dict]
    model: str
    usage: dict


