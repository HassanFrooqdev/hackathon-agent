from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field

from backend.models import ActivityType, MessageRole, PyObjectId, UserRole

# --- Auth Schemas ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role: UserRole = UserRole.STUDENT

class UserInDB(UserBase):
    id: PyObjectId = Field(alias="_id")
    hashed_password: str
    role: UserRole
    is_active: bool

    class Config:
        from_attributes = True
        json_encoders = {PyObjectId: str}

class UserResponse(UserBase):
    id: PyObjectId
    role: UserRole
    is_active: bool

    class Config:
        from_attributes = True
        json_encoders = {PyObjectId: str}

# --- Student Schemas ---
class StudentBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    student_id: str
    date_of_birth: date
    major: str
    department: str
    contact_number: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None

class StudentCreate(StudentBase):
    password: str

class StudentUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    student_id: Optional[str] = None
    date_of_birth: Optional[date] = None
    enrollment_date: Optional[date] = None
    major: Optional[str] = None
    department: Optional[str] = None
    contact_number: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None
    is_active: Optional[bool] = None

class StudentResponse(StudentBase):
    id: PyObjectId = Field(alias="_id")
    enrollment_date: date
    is_active: bool

    class Config:
        from_attributes = True
        json_encoders = {PyObjectId: str}

# --- Activity Log Schemas ---
class ActivityLogBase(BaseModel):
    user_id: PyObjectId
    activity_type: ActivityType
    description: str
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

class ActivityLogCreate(ActivityLogBase):
    pass

class ActivityLogResponse(ActivityLogBase):
    id: PyObjectId = Field(alias="_id")
    created_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {PyObjectId: str}

# --- Chat Schemas ---
class MessageBase(BaseModel):
    role: MessageRole
    content: str

class MessageCreate(MessageBase):
    pass

class MessageResponse(MessageBase):
    id: PyObjectId = Field(alias="_id")
    thread_id: PyObjectId
    created_at: datetime
    pii_redacted: bool

    class Config:
        from_attributes = True
        json_encoders = {PyObjectId: str}

class ThreadBase(BaseModel):
    title: str
    tags: List[str] = []

class ThreadCreate(ThreadBase):
    pass

class ThreadResponse(ThreadBase):
    id: PyObjectId = Field(alias="_id")
    user_id: PyObjectId
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {PyObjectId: str}

class ChatRequest(BaseModel):
    message: str
    thread_id: Optional[PyObjectId] = None

class ChatResponse(BaseModel):
    thread_id: PyObjectId
    message: MessageResponse
    full_response: dict # Raw response from the LLM

# --- Tool Schemas ---
class ToolSchema(BaseModel):
    name: str
    description: str
    parameters: dict

class ToolCode(BaseModel):
    code: str

class ToolOutput(BaseModel):
    tool_name: str
    output: str

class ToolExecutionRequest(BaseModel):
    tool_name: str
    tool_args: dict

class ToolExecutionResponse(BaseModel):
    tool_name: str
    output: str
    error: Optional[str] = None

# --- PII Schemas ---
class PIIEntity(BaseModel):
    entity_type: str
    text: str
    start: int
    end: int

class PIIResponse(BaseModel):
    text: str
    entities: List[PIIEntity]

# --- Health Check ---
class HealthCheckResponse(BaseModel):
    status: str = "ok"
    mongodb_status: str
    openai_status: str
    version: str = "1.0.0"

# --- General API Response ---
class APIResponse(BaseModel):
    message: str
    data: Optional[dict] = None
    status_code: int = 200

class ErrorResponse(BaseModel):
    detail: str
    status_code: int = 400


