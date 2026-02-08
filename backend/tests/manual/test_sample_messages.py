"""
Manual test: Create sample Message records
"""
from backend.models import Message, Conversation
from backend.db import SessionLocal


def manual_test_create_sample_messages():
    """Manual test for creating sample Message records"""
    print("Testing Message creation...")
    
    # Create a new message
    with SessionLocal() as session:
        # First create a conversation to associate with the message
        conversation = Conversation(user_id="test-user-123")
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
        
        print(f"Created conversation with ID: {conversation.id}")
        
        # Create a sample message
        message = Message(
            user_id="test-user-123",
            conversation_id=conversation.id,
            role="user",
            content="This is a test message"
        )
        
        session.add(message)
        session.commit()
        session.refresh(message)
        
        print(f"Created message: {message.content} with ID: {message.id}")
        
        # Verify the message was created
        retrieved_msg = session.get(Message, message.id)
        if retrieved_msg:
            print(f"Successfully retrieved message: {retrieved_msg.content}")
        else:
            print("Failed to retrieve message")
    
    print("Message creation test completed")


if __name__ == "__main__":
    manual_test_create_sample_messages()