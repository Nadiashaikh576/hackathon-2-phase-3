"""
Manual test: Create sample Conversation records
"""
from backend.models import Conversation
from backend.db import SessionLocal


def manual_test_create_sample_conversations():
    """Manual test for creating sample Conversation records"""
    print("Testing Conversation creation...")
    
    # Create a new conversation
    with SessionLocal() as session:
        # Create a sample conversation
        conversation = Conversation(
            user_id="test-user-123"
        )
        
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
        
        print(f"Created conversation with ID: {conversation.id}")
        
        # Verify the conversation was created
        retrieved_conv = session.get(Conversation, conversation.id)
        if retrieved_conv:
            print(f"Successfully retrieved conversation with ID: {retrieved_conv.id}")
        else:
            print("Failed to retrieve conversation")
    
    print("Conversation creation test completed")


if __name__ == "__main__":
    manual_test_create_sample_conversations()