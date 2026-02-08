"""
Contract test for complete_task MCP tool
"""
import pytest
from unittest.mock import patch, MagicMock
from mcp_server import complete_task


def test_complete_task_success():
    """Test that complete_task returns the correct response format on success"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock the task object that will be returned
        mock_task = MagicMock()
        mock_task.id = "test-task-id"
        mock_task.user_id = "test-user"
        mock_task.completed = False
        
        # Configure the mock session to return our mock task
        mock_session.__enter__.return_value = mock_session
        mock_session.get.return_value = mock_task
        mock_session.commit.return_value = None
        
        # Call the function
        result = complete_task(user_id="test-user", task_id="test-task-id")
        
        # Verify the result format
        assert result["status"] == "success"
        assert "data" in result
        assert result["data"]["task_id"] == "test-task-id"
        assert result["data"]["status"] == "completed"


def test_complete_task_not_found():
    """Test that complete_task returns error when task is not found"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Configure the mock session to return None (task not found)
        mock_session.__enter__.return_value = mock_session
        mock_session.get.return_value = None
        
        # Call the function
        result = complete_task(user_id="test-user", task_id="nonexistent-task")
        
        # Verify the result format
        assert result["status"] == "error"
        assert result["code"] == 404
        assert "Task not found" in result["message"]


def test_complete_task_wrong_user():
    """Test that complete_task returns error when task doesn't belong to user"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock the task object with different user_id
        mock_task = MagicMock()
        mock_task.id = "test-task-id"
        mock_task.user_id = "other-user"
        
        # Configure the mock session to return our mock task
        mock_session.__enter__.return_value = mock_session
        mock_session.get.return_value = mock_task
        
        # Call the function
        result = complete_task(user_id="test-user", task_id="test-task-id")
        
        # Verify the result format
        assert result["status"] == "error"
        assert result["code"] == 404
        assert "Task not found" in result["message"]