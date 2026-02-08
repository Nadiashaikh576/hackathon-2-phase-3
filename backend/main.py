from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from typing import Optional
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from db import SessionLocal, create_db_and_tables
from models import Conversation, Message

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Initializing database...")
    create_db_and_tables()  # This would be handled by the models module
    print("Database initialized.")
    yield
    # Shutdown
    print("Shutting down...")


app = FastAPI(
    title="Chat API",
    description="API for the Chat application",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
from routes.chat import router as chat_router
app.include_router(chat_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Chat API"}

# Define the request model
class ChatRequest(BaseModel):
    conversation_id: Optional[int] = None
    message: str

@app.post("/api/{user_id}/chat")
def chat(user_id: str, payload: ChatRequest):
    db = SessionLocal()

    try:
        # Get or create conversation
        if payload.conversation_id:
            # In a real implementation, we'd need to adjust the model to use integer IDs
            # For now, we'll implement with the UUID approach from the models
            conv = db.query(Conversation).filter(
                Conversation.id == str(payload.conversation_id),
                Conversation.user_id == user_id
            ).first()
            
            if not conv:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Conversation not found"
                )
        else:
            # Create new conversation
            conv = Conversation(user_id=user_id)
            db.add(conv)
            db.commit()
            db.refresh(conv)

        # Save user message
        user_msg = Message(
            user_id=user_id,
            conversation_id=conv.id,
            role="user",
            content=payload.message
        )
        db.add(user_msg)
        db.commit()

        # Load history
        history = db.query(Message).filter(
            Message.conversation_id == conv.id
        ).all()

        # Run AI Agent
        result = run_agent(user_id, history, payload.message)

        # Save assistant message
        ai_msg = Message(
            user_id=user_id,
            conversation_id=conv.id,
            role="assistant",
            content=result["response"]
        )
        db.add(ai_msg)
        db.commit()

        return {
            "conversation_id": int(conv.id),
            "response": result["response"],
            "tool_calls": result.get("tool_calls", [])
        }
    finally:
        db.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)