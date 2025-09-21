from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from backend.db import get_students_collection
from backend.dependencies import get_current_staff_or_admin_user, get_current_active_user, get_current_admin_user
from backend.models import Student, User
from backend.schemas import StudentCreate, StudentResponse, StudentUpdate
from backend.crud import create_student, get_student_by_id, get_students, update_student, delete_student, get_student_by_student_id_field
from backend.auth import get_password_hash
from backend.telemetry import logger

router = APIRouter()

@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED, summary="Create a new student (Staff/Admin only)")
async def create_new_student(
    student_in: StudentCreate,
    collection = Depends(get_students_collection),
    current_user: User = Depends(get_current_staff_or_admin_user)
):
    existing_student = await get_student_by_student_id_field(collection, student_in.student_id)
    if existing_student:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Student ID already exists")
    
    hashed_password = get_password_hash(student_in.password)
    student = await create_student(collection, student_in, hashed_password)
    logger.info(f"Student created: {student.student_id} by user {current_user.id}")
    return StudentResponse.model_validate(student)

@router.get("/", response_model=List[StudentResponse], summary="Get all students (Staff/Admin only)")
async def get_all_students(
    skip: int = 0,
    limit: int = 100,
    collection = Depends(get_students_collection),
    current_user: User = Depends(get_current_staff_or_admin_user)
):
    students = await get_students(collection, skip=skip, limit=limit)
    return [StudentResponse.model_validate(s) for s in students]

@router.get("/{student_id}", response_model=StudentResponse, summary="Get student by ID")
async def get_student_by_id_endpoint(
    student_id: str,
    collection = Depends(get_students_collection),
    current_user: User = Depends(get_current_active_user)
):
    student = await get_student_by_id(collection, student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return StudentResponse.model_validate(student)

@router.put("/{student_id}", response_model=StudentResponse, summary="Update student information (Staff/Admin only)")
async def update_student_info(
    student_id: str,
    student_update: StudentUpdate,
    collection = Depends(get_students_collection),
    current_user: User = Depends(get_current_staff_or_admin_user)
):
    updated_student = await update_student(collection, student_id, student_update)
    if not updated_student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    logger.info(f"Student updated: {student_id} by user {current_user.id}")
    return StudentResponse.model_validate(updated_student)

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a student (Admin only)")
async def delete_student_endpoint(
    student_id: str,
    collection = Depends(get_students_collection),
    current_user: User = Depends(get_current_admin_user)
):
    deleted = await delete_student(collection, student_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    logger.info(f"Student deleted: {student_id} by user {current_user.id}")
    return


