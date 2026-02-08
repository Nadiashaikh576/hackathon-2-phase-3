"""
Manual test: Create sample Task records
"""
from backend.models import Task
from backend.db import SessionLocal


def manual_test_create_sample_tasks():
    """Manual test for creating sample Task records"""
    print("Testing Task creation...")
    
    # Create a new task
    with SessionLocal() as session:
        # Create a sample task
        task = Task(
            user_id="test-user-123",
            title="Sample Task",
            description="This is a sample task for testing",
            completed=False
        )
        
        session.add(task)
        session.commit()
        session.refresh(task)
        
        print(f"Created task: {task.title} with ID: {task.id}")
        
        # Verify the task was created
        retrieved_task = session.get(Task, task.id)
        if retrieved_task:
            print(f"Successfully retrieved task: {retrieved_task.title}")
        else:
            print("Failed to retrieve task")
    
    print("Task creation test completed")


if __name__ == "__main__":
    manual_test_create_sample_tasks()