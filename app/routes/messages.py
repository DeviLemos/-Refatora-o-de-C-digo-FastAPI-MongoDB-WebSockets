from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database import get_messages, create_message, update_message, delete_message

router = APIRouter()

class Message(BaseModel):
    text: str
    author: str

# GET /messages/
@router.get("/")
async def read_messages():
    return await get_messages()

# POST /messages/
@router.post("/")
async def post_message(message: Message):
    message_id = await create_message(message.dict())
    return {"id": message_id}

# PUT /messages/{message_id}
@router.put("/{message_id}")
async def put_message(message_id: str, message: Message):
    updated = await update_message(message_id, message.dict())
    if updated:
        return {"message": "Atualizado com sucesso"}
    raise HTTPException(status_code=404, detail="Mensagem não encontrada")

# DELETE /messages/{message_id}
@router.delete("/{message_id}")
async def delete_message_route(message_id: str):
    deleted = await delete_message(message_id)
    if deleted:
        return {"message": "Deletado com sucesso"}
    raise HTTPException(status_code=404, detail="Mensagem não encontrada")
