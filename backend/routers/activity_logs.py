from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from backend.db import get_activity_logs_collection
from backend.dependencies import get_current_admin_user
from backend.models import User
from backend.schemas import ActivityLogResponse
from backend.crud import get_activity_logs

router = APIRouter()

@router.get("/", response_model=List[ActivityLogResponse], summary="Get all activity logs (Admin only)")
async def get_all_activity_logs(
    skip: int = 0,
    limit: int = 100,
    collection = Depends(get_activity_logs_collection),
    current_user: User = Depends(get_current_admin_user)
):
    logs = await get_activity_logs(collection, skip=skip, limit=limit)
    return [ActivityLogResponse.model_validate(log) for log in logs]


