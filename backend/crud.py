from datetime import datetime
from typing import List, Optional

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorCollection

from backend.models import ActivityLog, Student, Thread, Message, User, PyObjectId
from backend.schemas import StudentCreate, StudentUpdate, UserCreate

# --- Generic CRUD Operations ---
async def create_item(collection: AsyncIOMotorCollection, item: dict):
    result = await collection.insert_one(item)
    return str(result.inserted_id)

async def get_item_by_id(collection: AsyncIOMotorCollection, item_id: str):
    return await collection.find_one({"_id": ObjectId(item_id)})

async def get_item_by_field(collection: AsyncIOMotorCollection, field_name: str, field_value: str):
    return await collection.find_one({field_name: field_value})

async def get_all_items(collection: AsyncIOMotorCollection, skip: int = 0, limit: int = 100):
    return await collection.find().skip(skip).limit(limit).to_list(length=limit)

async def update_item(collection: AsyncIOMotorCollection, item_id: str, data: dict):
    await collection.update_one({"_id": ObjectId(item_id)}, {"$set": data})
    return await get_item_by_id(collection, item_id)

async def delete_item(collection: AsyncIOMotorCollection, item_id: str):
    result = await collection.delete_one({"_id": ObjectId(item_id)})
    return result.deleted_count > 0

# --- User CRUD ---
async def create_user(collection: AsyncIOMotorCollection, user: UserCreate, hashed_password: str) -> User:
    user_dict = user.model_dump(exclude_unset=True)
    user_dict["hashed_password"] = hashed_password
    del user_dict["password"]
    user_dict["is_active"] = True
    user_dict["created_at"] = user_dict["updated_at"] = datetime.utcnow()
    
    result = await collection.insert_one(user_dict)
    user_dict["_id"] = result.inserted_id
    return User(**user_dict)

async def get_user_by_email(collection: AsyncIOMotorCollection, email: str) -> Optional[User]:
    user_data = await collection.find_one({"email": email})
    if user_data:
        # Convert ObjectId to string
        user_data["_id"] = str(user_data["_id"])
        return User(**user_data)
    return None

async def get_user_by_id(collection: AsyncIOMotorCollection, user_id: PyObjectId) -> Optional[User]:
    user_data = await collection.find_one({"_id": ObjectId(user_id)})
    if user_data:
        user_data["_id"] = str(user_data["_id"])
        return User(**user_data)
    return None

# --- Student CRUD ---
async def create_student(collection: AsyncIOMotorCollection, student: StudentCreate, hashed_password: str) -> Student:
    student_dict = student.model_dump(exclude_unset=True)
    student_dict["hashed_password"] = hashed_password
    student_dict["is_active"] = True
    student_dict["role"] = "student"
    student_dict["created_at"] = student_dict["updated_at"] = datetime.utcnow()
    
    result = await collection.insert_one(student_dict)
    student_dict["_id"] = result.inserted_id
    return Student(**student_dict)

async def get_student_by_id(collection: AsyncIOMotorCollection, student_id: str) -> Optional[Student]:
    student_data = await collection.find_one({"_id": ObjectId(student_id)})
    if student_data:
        return Student(**student_data)
    return None

async def get_student_by_student_id_field(collection: AsyncIOMotorCollection, student_id_field: str) -> Optional[Student]:
    student_data = await collection.find_one({"student_id": student_id_field})
    if student_data:
        return Student(**student_data)
    return None

async def get_students(collection: AsyncIOMotorCollection, skip: int = 0, limit: int = 100) -> List[Student]:
    students_data = await collection.find().skip(skip).limit(limit).to_list(length=limit)
    return [Student(**data) for data in students_data]

async def update_student(collection: AsyncIOMotorCollection, student_id: str, student_update: StudentUpdate) -> Optional[Student]:
    update_data = student_update.model_dump(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()
    
    await collection.update_one({"_id": ObjectId(student_id)}, {"$set": update_data})
    return await get_student_by_id(collection, student_id)

async def delete_student(collection: AsyncIOMotorCollection, student_id: str) -> bool:
    result = await collection.delete_one({"_id": ObjectId(student_id)})
    return result.deleted_count > 0

# --- Activity Log CRUD ---
async def create_activity_log(collection: AsyncIOMotorCollection, log: ActivityLog) -> ActivityLog:
    log_dict = log.model_dump(exclude_unset=True)
    log_dict["created_at"] = datetime.utcnow()
    result = await collection.insert_one(log_dict)
    log_dict["_id"] = result.inserted_id
    return ActivityLog(**log_dict)

async def get_activity_logs(collection: AsyncIOMotorCollection, user_id: Optional[PyObjectId] = None, skip: int = 0, limit: int = 100) -> List[ActivityLog]:
    query = {}
    if user_id:
        query["user_id"] = user_id
    logs_data = await collection.find(query).sort("created_at", -1).skip(skip).limit(limit).to_list(length=limit)
    return [ActivityLog(**data) for data in logs_data]

# --- Thread CRUD ---
async def create_thread(collection: AsyncIOMotorCollection, thread: Thread) -> Thread:
    thread_dict = thread.model_dump(exclude_unset=True)
    thread_dict["created_at"] = thread_dict["updated_at"] = datetime.utcnow()
    result = await collection.insert_one(thread_dict)
    thread_dict["_id"] = result.inserted_id
    return Thread(**thread_dict)

async def get_thread_by_id(collection: AsyncIOMotorCollection, thread_id: PyObjectId) -> Optional[Thread]:
    thread_data = await collection.find_one({"_id": ObjectId(thread_id)})
    if thread_data:
        return Thread(**thread_data)
    return None

async def get_threads_by_user(collection: AsyncIOMotorCollection, user_id: PyObjectId, skip: int = 0, limit: int = 100) -> List[Thread]:
    threads_data = await collection.find({"user_id": user_id}).sort("updated_at", -1).skip(skip).limit(limit).to_list(length=limit)
    return [Thread(**data) for data in threads_data]

async def update_thread(collection: AsyncIOMotorCollection, thread_id: PyObjectId, title: Optional[str] = None, tags: Optional[List[str]] = None) -> Optional[Thread]:
    update_data = {"updated_at": datetime.utcnow()}
    if title:
        update_data["title"] = title
    if tags is not None:
        update_data["tags"] = tags
    
    await collection.update_one({"_id": ObjectId(thread_id)}, {"$set": update_data})
    return await get_thread_by_id(collection, thread_id)

async def delete_thread(collection: AsyncIOMotorCollection, thread_id: PyObjectId) -> bool:
    result = await collection.delete_one({"_id": ObjectId(thread_id)})
    return result.deleted_count > 0

# --- Message CRUD ---
async def create_message(collection: AsyncIOMotorCollection, message: Message) -> Message:
    message_dict = message.model_dump(exclude_unset=True)
    message_dict["created_at"] = datetime.utcnow()
    result = await collection.insert_one(message_dict)
    message_dict["_id"] = result.inserted_id
    return Message(**message_dict)

async def get_messages_by_thread(collection: AsyncIOMotorCollection, thread_id: PyObjectId, skip: int = 0, limit: int = 100) -> List[Message]:
    messages_data = await collection.find({"thread_id": thread_id}).sort("created_at", 1).skip(skip).limit(limit).to_list(length=limit)
    return [Message(**data) for data in messages_data]

async def delete_messages_by_thread(collection: AsyncIOMotorCollection, thread_id: PyObjectId) -> int:
    result = await collection.delete_many({"thread_id": thread_id})
    return result.deleted_count


