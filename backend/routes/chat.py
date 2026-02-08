from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from pydantic import BaseModel
from sqlmodel import Session
from datetime import datetime
import uuid

from models import Message, Conversation, ToolCall, get_session
from ai_agent import run_agent

router = APIRouter(prefix="/api/{user_id}", tags=["chat"])

# Request and Response models
class ChatRequest(BaseModel):
    conversation_id: Optional[int] = None
    message: str


class ToolCallResponse(BaseModel):
    tool_name: str
    arguments: dict
    result: dict


class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: list[str]


@router.post("/chat", response_model=ChatResponse)
def chat(user_id: str, payload: ChatRequest, db: Session = Depends(get_session)):
    """
    Handle chat messages from the user and return responses from the AI agent.
    The AI agent processes the message and may call MCP tools to perform task operations.
    """
    # Get or create conversation
    conv = None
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
    
    # Track tool calls if they exist
    if "tool_calls" in result and result["tool_calls"]:
        for tool_call in result["tool_calls"]:
            tool_call_record = ToolCall(
                conversation_id=conv.id,
                message_id=ai_msg.id,
                tool_name=tool_call.get("tool_name", ""),
                arguments=tool_call.get("arguments", {}),
                result=tool_call.get("result", {})
            )
            db.add(tool_call_record)
    
    db.commit()
    
    # Prepare response
    response = ChatResponse(
        conversation_id=int(conv.id),
        response=result["response"],
        tool_calls=result.get("tool_calls", [])
    )
    
    return response