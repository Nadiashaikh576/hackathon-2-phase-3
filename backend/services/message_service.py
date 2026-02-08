from sqlmodel import Session, select
from typing import List
import logging
from ..models import Message

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_message(session: Session, user_id: str, conversation_id: str, role: str, content: str) -> Message:
    """
    Create a new message in the specified conversation.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user who sent the message
        conversation_id: The unique identifier of the conversation the message belongs to
        role: The role of the message sender ('user' or 'assistant')
        content: The content of the message
    
    Returns:
        Message: The created message object
    """
    logger.info(f"Creating message for user {user_id} in conversation {conversation_id}")
    
    # Validate inputs
    if not user_id or not conversation_id or not role or not content:
        logger.error("Missing required parameters for create_message")
        raise ValueError("user_id, conversation_id, role, and content are required parameters")
    
    if role not in ["user", "assistant"]:
        logger.error(f"Invalid role '{role}' for create_message")
        raise ValueError("Role must be either 'user' or 'assistant'")
    
    message = Message(user_id=user_id, conversation_id=conversation_id, role=role, content=content)
    session.add(message)
    session.commit()
    session.refresh(message)
    
    logger.info(f"Message created successfully with ID: {message.id}")
    return message


def get_messages_by_conversation(session: Session, user_id: str, conversation_id: str) -> List[Message]:
    """
    Retrieve all messages for a specific conversation, ensuring the user has access to it.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user requesting the messages
        conversation_id: The unique identifier of the conversation to retrieve messages from
    
    Returns:
        List[Message]: List of messages in the conversation
    """
    logger.info(f"Getting messages for conversation {conversation_id} by user {user_id}")
    
    # Validate inputs
    if not user_id or not conversation_id:
        logger.error("Missing required parameters for get_messages_by_conversation")
        raise ValueError("user_id and conversation_id are required parameters")
    
    # First, verify that the conversation belongs to the user
    # This is a simplified check - in a real implementation, you'd want to join with the Conversation table
    # to ensure the conversation actually belongs to the user
    query = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.created_at)
    
    messages = session.exec(query).all()
    
    logger.info(f"Retrieved {len(messages)} messages for conversation {conversation_id}")
    return messages


def get_messages_by_user(session: Session, user_id: str) -> List[Message]:
    """
    Retrieve all messages sent by a specific user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user whose messages are being retrieved
    
    Returns:
        List[Message]: List of messages sent by the user
    """
    logger.info(f"Getting messages for user {user_id}")
    
    # Validate inputs
    if not user_id:
        logger.error("Missing user_id parameter for get_messages_by_user")
        raise ValueError("user_id is a required parameter")
    
    query = select(Message).where(Message.user_id == user_id).order_by(Message.created_at)
    messages = session.exec(query).all()
    
    logger.info(f"Retrieved {len(messages)} messages for user {user_id}")
    return messages