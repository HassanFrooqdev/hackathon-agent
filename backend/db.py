from motor.motor_asyncio import AsyncIOMotorClient
from backend.config import settings

class Database:
    client: AsyncIOMotorClient = None
    db = None

db = Database()

async def connect_to_mongo():
    db.client = AsyncIOMotorClient(settings.MONGO_URI)
    db.db = db.client[settings.MONGO_DB_NAME]
    print(f"Connected to MongoDB: {settings.MONGO_DB_NAME}")

async def close_mongo_connection():
    db.client.close()
    print("Closed MongoDB connection")

def get_database():
    return db.db

def get_users_collection():
    return db.db["users"]

def get_students_collection():
    return db.db["students"]

def get_activity_logs_collection():
    return db.db["activity_logs"]

def get_threads_collection():
    return db.db["threads"]

def get_messages_collection():
    return db.db["messages"]

