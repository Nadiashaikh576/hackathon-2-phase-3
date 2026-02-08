"""
Contract test for list_tasks MCP tool
"""
import pytest
from unittest.mock import patch, MagicMock
from mcp_server import list_tasks


def test_list_tasks_success():
    """Test that list_tasks returns the correct response format on success"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock the task objects that will be returned
        mock_task1 = MagicMock()
        mock_task1.id = "task1"
        mock_task1.title = "Task 1"
        mock_task1.description = "Description 1"
        mock_task1.completed = False
        mock_task1.created_at = "2023-01-01T00:00:00"
        mock_task1.updated_at = "2023-01-01T00:00:00"
        
        mock_task2 = MagicMock()
        mock_task2.id = "task2"
        mock_task2.title = "Task 2"
        mock_task2.description = "Description 2"
        mock_task2.completed = True
        mock_task2.created_at = "2023-01-01T00:00:00"
        mock_task2.updated_at = "2023-01-01T00:00:00"
        
        # Configure the mock session to return our mock tasks
        mock_session.__enter__.return_value = mock_session
        mock_session.exec.return_value.all.return_value = [mock_task1, mock_task2]
        
        # Call the function
        result = list_tasks(user_id="test-user")
        
        # Verify the result format
        assert result["status"] == "success"
        assert "data" in result
        assert "tasks" in result["data"]
        assert len(result["data"]["tasks"]) == 2
        assert result["data"]["tasks"][0]["id"] == "task1"
        assert result["data"]["tasks"][0]["title"] == "Task 1"
        assert result["data"]["tasks"][0]["completed"] == False


def test_list_tasks_missing_user_id():
    """Test that list_tasks returns error when user_id is missing"""
    result = list_tasks(user_id="")
    
    assert result["status"] == "error"
    assert result["code"] == 400
    assert "user_id is a required parameter" in result["message"]