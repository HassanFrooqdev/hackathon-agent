from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from backend.auth import create_access_token, verify_password, get_password_hash
from backend.db import get_database
from backend.dependencies import get_current_active_user
from backend.models import User, UserRole
from backend.schemas import Token, UserCreate, UserResponse
from backend.crud import create_user, get_user_by_email
from backend.settings import settings
from backend.telemetry import logger

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(user_in: UserCreate):
    db = get_database()
    existing_user = await get_user_by_email(db.users, user_in.email)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    
    hashed_password = get_password_hash(user_in.password)
    user = await create_user(db.users, user_in, hashed_password)
    logger.info(f"User registered: {user.email} (ID: {user.id}, Role: {user.role.value})")
    return UserResponse.model_validate(user)

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    db = get_database()
    user = await get_user_by_email(db.users, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "role": user.role.value if hasattr(user.role, 'value') else user.role},
        expires_delta=access_token_expires
    )
    role_value = user.role.value if hasattr(user.role, 'value') else user.role
    logger.info(f"User logged in: {user.email} (ID: {user.id}, Role: {role_value})")
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=UserResponse)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    return UserResponse.model_validate(current_user)


