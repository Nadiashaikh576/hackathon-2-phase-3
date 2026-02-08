from sqlmodel import Session, select
from typing import List
import logging
from ..models import Conversation

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_conversation(session: Session, user_id: str) -> Conversation:
    """
    Create a new conversation for the specified user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user for whom the conversation is being created
    
    Returns:
        Conversation: The created conversation object
    """
    logger.info(f"Creating conversation for user {user_id}")
    
    # Validate inputs
    if not user_id:
        logger.error("Missing required parameter for create_conversation")
        raise ValueError("user_id is a required parameter")
    
    conversation = Conversation(user_id=user_id)
    session.add(conversation)
    session.commit()
    session.refresh(conversation)
    
    logger.info(f"Conversation created successfully with ID: {conversation.id}")
    return conversation


def get_conversations(session: Session, user_id: str) -> List[Conversation]:
    """
    Retrieve a list of conversations for the specified user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user whose conversations are being retrieved
    
    Returns:
        List[Conversation]: List of conversations belonging to the user
    """
    logger.info(f"Getting conversations for user {user_id}")
    
    # Validate inputs
    if not user_id:
        logger.error("Missing user_id parameter for get_conversations")
        raise ValueError("user_id is a required parameter")
    
    query = select(Conversation).where(Conversation.user_id == user_id)
    conversations = session.exec(query).all()
    
    logger.info(f"Retrieved {len(conversations)} conversations for user {user_id}")
    return conversations


def get_conversation_by_id(session: Session, user_id: str, conversation_id: str) -> Conversation:
    """
    Retrieve a specific conversation by its ID for the specified user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user who owns the conversation
        conversation_id: The unique identifier of the conversation to retrieve
    
    Returns:
        Conversation: The requested conversation object
    """
    logger.info(f"Getting conversation {conversation_id} for user {user_id}")
    
    # Validate inputs
    if not user_id or not conversation_id:
        logger.error("Missing required parameters for get_conversation_by_id")
        raise ValueError("user_id and conversation_id are required parameters")
    
    conversation = session.get(Conversation, conversation_id)
    
    # Verify conversation exists and belongs to user
    if not conversation or conversation.user_id != user_id:
        logger.warning(f"Conversation {conversation_id} not found or doesn't belong to user {user_id}")
        raise ValueError("Conversation not found or access denied")
    
    logger.info(f"Retrieved conversation {conversation_id} for user {user_id}")
    return conversation