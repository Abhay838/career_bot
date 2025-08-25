from fastapi import APIRouter
from chat_model import ChatRequest, ChatResponse
from bot_service import CareerBot


router = APIRouter()
bot = CareerBot()

@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(request:ChatRequest):
    reply = bot.chat(request.message,history=[],user_id="Abhay122" )
    return {"reply":reply}