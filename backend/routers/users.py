from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from backend.db import get_database
from backend.dependencies import get_current_admin_user
from backend.models import User, UserRole
from backend.schemas import UserResponse
from backend.crud import get_all_items, get_item_by_id, update_item, delete_item
from backend.telemetry import logger

router = APIRouter()

@router.get("/", response_model=List[UserResponse], summary="Get all users (Admin only)")
async def get_all_users(current_user: User = Depends(get_current_admin_user)):
    db = get_database()
    users_data = await get_all_items(db.users)
    return [UserResponse.model_validate(user) for user in users_data]

@router.get("/{user_id}", response_model=UserResponse, summary="Get user by ID (Admin only)")
async def get_user_by_id_endpoint(user_id: str, current_user: User = Depends(get_current_admin_user)):
    db = get_database()
    user_data = await get_item_by_id(db.users, user_id)
    if not user_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return UserResponse.model_validate(user_data)

@router.put("/{user_id}/role", response_model=UserResponse, summary="Update user role (Admin only)")
async def update_user_role(user_id: str, new_role: UserRole, current_user: User = Depends(get_current_admin_user)):
    db = get_database()
    user_data = await get_item_by_id(db.users, user_id)
    if not user_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    updated_user = await update_item(db.users, user_id, {"role": new_role})
    logger.info(f"User role updated: {user_id} to {new_role} (Admin: {current_user.id})")
    return UserResponse.model_validate(updated_user)

@router.put("/{user_id}/status", response_model=UserResponse, summary="Update user active status (Admin only)")
async def update_user_status(user_id: str, is_active: bool, current_user: User = Depends(get_current_admin_user)):
    db = get_database()
    user_data = await get_item_by_id(db.users, user_id)
    if not user_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    updated_user = await update_item(db.users, user_id, {"is_active": is_active})
    logger.info(f"User status updated: {user_id} to {is_active} (Admin: {current_user.id})")
    return UserResponse.model_validate(updated_user)

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete user (Admin only)")
async def delete_user_endpoint(user_id: str, current_user: User = Depends(get_current_admin_user)):
    db = get_database()
    deleted = await delete_item(db.users, user_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    logger.info(f"User deleted: {user_id} (Admin: {current_user.id})")
    return


