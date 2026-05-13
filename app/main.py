from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.ai_client import ask_Ai
from app.database import save_chat , get_chat_history


app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message : str
    
@app.post("/chat")
def chat(request: ChatRequest):
    history=get_chat_history("101")
    reply = ask_Ai(request.message,history)
    
    save_chat(
        user_id="101",
        user_message=request.message,
        bot_reply=reply
    )
    
    return {"reply": reply}

@app.get("/history/{user_id}")
def history(user_id :str):
    chats =get_chat_history(user_id)
    
    return{
        "history": chats
    }



    