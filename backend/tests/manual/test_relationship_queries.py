"""
Manual test: Query relationships between entities
"""
from backend.models import Conversation, Message, Task
from backend.db import SessionLocal


def manual_test_query_relationships():
    """Manual test for querying relationships between entities"""
    print("Testing relationships between entities...")
    
    with SessionLocal() as session:
        # Create a conversation
        conversation = Conversation(user_id="test-user-123")
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
        
        print(f"Created conversation with ID: {conversation.id}")
        
        # Create messages for the conversation
        message1 = Message(
            user_id="test-user-123",
            conversation_id=conversation.id,
            role="user",
            content="First message in conversation"
        )
        
        message2 = Message(
            user_id="test-user-123",
            conversation_id=conversation.id,
            role="assistant",
            content="Response to first message"
        )
        
        session.add(message1)
        session.add(message2)
        session.commit()
        
        print(f"Created {len([message1, message2])} messages for conversation {conversation.id}")
        
        # Query messages for the conversation
        messages_in_conversation = session.query(Message).filter(
            Message.conversation_id == conversation.id
        ).all()
        
        print(f"Found {len(messages_in_conversation)} messages in conversation {conversation.id}")
        
        # Create a task for the user
        task = Task(
            user_id="test-user-123",
            title="Test task for relationship testing",
            description="This task is for testing user relationships"
        )
        
        session.add(task)
        session.commit()
        session.refresh(task)
        
        print(f"Created task with ID: {task.id} for user test-user-123")
        
        # Query tasks for the user
        user_tasks = session.query(Task).filter(
            Task.user_id == "test-user-123"
        ).all()
        
        print(f"Found {len(user_tasks)} tasks for user test-user-123")
        
        print("Relationship query test completed")


if __name__ == "__main__":
    manual_test_query_relationships()