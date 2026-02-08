"""
Integration test for natural language task operations
"""
import pytest
from fastapi.testclient import TestClient
from main import app
from models import Task, Conversation, Message, create_tables
from sqlmodel import Session, select
from database import engine
from unittest.mock import patch
import json


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def db_session():
    """Create a clean database session for testing"""
    session = Session(engine)
    try:
        # Create tables for test
        create_tables()
        yield session
    finally:
        session.close()


def test_add_task_via_natural_language(client, db_session):
    """Test adding a task using natural language"""
    # Clear any existing tasks for the test user
    db_session.exec(select(Task).where(Task.user_id == "test_user_1")).delete()
    db_session.commit()
    
    # Mock the OpenAI API response to simulate the AI recognizing an add_task intent
    mock_response = type('MockResponse', (), {
        'choices': [{
            'message': type('MockMessage', (), {
                'tool_calls': [{
                    'id': 'call_1',
                    'function': type('MockFunction', (), {
                        'name': 'add_task',
                        'arguments': json.dumps({
                            'user_id': 'test_user_1',
                            'title': 'Buy groceries',
                            'description': 'Milk and bread'
                        })
                    })()
                }],
                'content': 'I have added the task "Buy groceries" for you.'
            })()
        }]
    })()
    
    with patch('openai.OpenAI') as mock_openai:
        mock_client_instance = mock_openai.return_value
        mock_client_instance.chat.completions.create.return_value = mock_response
        
        # Send a natural language request to add a task
        response = client.post(
            "/api/test_user_1/chat",
            json={
                "message": "Add a task to buy groceries"
            }
        )
        
        # Verify the response
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "tool_calls" in data
        assert len(data["tool_calls"]) > 0
        
        # Verify the task was added to the database
        tasks = db_session.exec(select(Task).where(Task.user_id == "test_user_1")).all()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"
        assert tasks[0].description == "Milk and bread"


def test_list_tasks_via_natural_language(client, db_session):
    """Test listing tasks using natural language"""
    # Add a test task to the database
    test_task = Task(
        user_id="test_user_1",
        title="Test task",
        description="Test description"
    )
    db_session.add(test_task)
    db_session.commit()
    
    # Mock the OpenAI API response to simulate the AI recognizing a list_tasks intent
    mock_response = type('MockResponse', (), {
        'choices': [{
            'message': type('MockMessage', (), {
                'tool_calls': [{
                    'id': 'call_1',
                    'function': type('MockFunction', (), {
                        'name': 'list_tasks',
                        'arguments': json.dumps({
                            'user_id': 'test_user_1',
                            'status': 'all'
                        })
                    })()
                }],
                'content': 'Here are your tasks: Test task'
            })()
        }]
    })()
    
    with patch('openai.OpenAI') as mock_openai:
        mock_client_instance = mock_openai.return_value
        mock_client_instance.chat.completions.create.return_value = mock_response
        
        # Send a natural language request to list tasks
        response = client.post(
            "/api/test_user_1/chat",
            json={
                "message": "Show me my tasks"
            }
        )
        
        # Verify the response
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "tool_calls" in data
        assert len(data["tool_calls"]) > 0
        assert data["tool_calls"][0]["tool_name"] == "list_tasks"


def test_complete_task_via_natural_language(client, db_session):
    """Test completing a task using natural language"""
    # Add a test task to the database
    test_task = Task(
        user_id="test_user_1",
        title="Incomplete task",
        description="Task to complete"
    )
    db_session.add(test_task)
    db_session.commit()
    
    # Mock the OpenAI API response to simulate the AI recognizing a complete_task intent
    mock_response = type('MockResponse', (), {
        'choices': [{
            'message': type('MockMessage', (), {
                'tool_calls': [{
                    'id': 'call_1',
                    'function': type('MockFunction', (), {
                        'name': 'complete_task',
                        'arguments': json.dumps({
                            'user_id': 'test_user_1',
                            'task_id': test_task.id
                        })
                    })()
                }],
                'content': f'I have marked the task "{test_task.title}" as completed.'
            })()
        }]
    })()
    
    with patch('openai.OpenAI') as mock_openai:
        mock_client_instance = mock_openai.return_value
        mock_client_instance.chat.completions.create.return_value = mock_response
        
        # Send a natural language request to complete a task
        response = client.post(
            "/api/test_user_1/chat",
            json={
                "message": f"Complete the task '{test_task.title}'"
            }
        )
        
        # Verify the response
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "tool_calls" in data
        assert len(data["tool_calls"]) > 0
        assert data["tool_calls"][0]["tool_name"] == "complete_task"
        
        # Verify the task was updated in the database
        updated_task = db_session.get(Task, test_task.id)
        assert updated_task is not None
        assert updated_task.completed is True