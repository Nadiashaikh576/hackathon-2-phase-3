"""
Contract test for add_task MCP tool
"""
import pytest
from unittest.mock import patch, MagicMock
from mcp_server import add_task


def test_add_task_success():
    """Test that add_task returns the correct response format on success"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock the task object that will be returned
        mock_task = MagicMock()
        mock_task.id = "test-task-id"
        mock_task.title = "Test Task"
        
        # Configure the mock session to return our mock task
        mock_session.__enter__.return_value = mock_session
        mock_session.add.return_value = None
        mock_session.commit.return_value = None
        mock_session.refresh.return_value = None
        mock_session.get.return_value = mock_task
        
        # Call the function
        result = add_task(user_id="test-user", title="Test Task", description="Test Description")
        
        # Verify the result format
        assert result["status"] == "success"
        assert "data" in result
        assert result["data"]["task_id"] == "test-task-id"
        assert result["data"]["status"] == "pending"
        assert result["data"]["title"] == "Test Task"


def test_add_task_missing_user_id():
    """Test that add_task returns error when user_id is missing"""
    result = add_task(user_id="", title="Test Task")
    
    assert result["status"] == "error"
    assert result["code"] == 400
    assert "user_id is a required parameter" in result["message"]


def test_add_task_missing_title():
    """Test that add_task returns error when title is missing"""
    result = add_task(user_id="test-user", title="")
    
    assert result["status"] == "error"
    assert result["code"] == 400
    assert "title is a required parameter" in result["message"]