import os
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
MONGO_DB = os.getenv("MONGO_DB")

client = AsyncIOMotorClient(MONGO_URL)
db = client[MONGO_DB]

async def get_messages(limit: int = 100):
    cursor = db.messages.find().limit(limit)
    messages = []
    async for m in cursor:
        m["id"] = str(m["_id"])
        del m["_id"]
        messages.append(m)
    return messages

async def create_message(message: dict):
    result = await db.messages.insert_one(message)
    return str(result.inserted_id)

async def update_message(message_id: str, data: dict):
    result = await db.messages.update_one({"_id": ObjectId(message_id)}, {"$set": data})
    return result.modified_count

async def delete_message(message_id: str):
    result = await db.messages.delete_one({"_id": ObjectId(message_id)})
    return result.deleted_count
