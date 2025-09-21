from typing import Generator, Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from pydantic import ValidationError

from backend.auth import decode_access_token
from backend.db import get_students_collection, get_activity_logs_collection, get_threads_collection, get_messages_collection, get_database
from backend.models import User, UserRole
from backend.schemas import TokenData
from backend.settings import settings
from backend.crud import get_user_by_email, get_user_by_id

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenData(email=email)
    except (JWTError, ValidationError):
        raise credentials_exception
    user = await get_user_by_email(get_database().users, email=token_data.email)
    if user is None:
        raise credentials_exception
    return user

def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

def get_current_admin_user(current_user: User = Depends(get_current_active_user)) -> User:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not an admin user")
    return current_user

def get_current_staff_or_admin_user(current_user: User = Depends(get_current_active_user)) -> User:
    if current_user.role not in [UserRole.ADMIN, UserRole.STAFF]:
        raise HTTPException(status_code=403, detail="Not a staff or admin user")
    return current_user

# --- Collection Dependencies ---
def get_students_collection_dependency():
    return get_students_collection()

def get_activity_logs_collection_dependency():
    return get_activity_logs_collection()

def get_threads_collection_dependency():
    return get_threads_collection()

def get_messages_collection_dependency():
    return get_messages_collection()

# --- PII Redaction Dependency ---
async def get_pii_redaction_status() -> bool:
    return settings.PII_REDACTION_ENABLED


