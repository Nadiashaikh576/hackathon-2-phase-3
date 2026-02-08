"""
Integration test for cross-user access prevention
"""
import pytest
from unittest.mock import patch, MagicMock
from mcp_server import add_task, list_tasks, complete_task, delete_task, update_task


def test_cross_user_access_prevention():
    """Test that users cannot access other users' tasks"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock a task that belongs to user2
        mock_task = MagicMock()
        mock_task.id = "task-for-user2"
        mock_task.user_id = "user2"
        mock_task.title = "Task for User 2"
        mock_task.completed = False
        
        # Configure the mock session
        mock_session.__enter__.return_value = mock_session
        mock_session.get.return_value = mock_task
        mock_session.commit.return_value = None
        mock_session.delete.return_value = None
        
        # Test that user1 cannot complete user2's task
        result = complete_task(user_id="user1", task_id="task-for-user2")
        assert result["status"] == "error"
        assert result["code"] == 404
        assert "Task not found" in result["message"]
        
        # Test that user1 cannot delete user2's task
        result = delete_task(user_id="user1", task_id="task-for-user2")
        assert result["status"] == "error"
        assert result["code"] == 404
        assert "Task not found" in result["message"]
        
        # Test that user1 cannot update user2's task
        result = update_task(user_id="user1", task_id="task-for-user2", title="Hacked Task")
        assert result["status"] == "error"
        assert result["code"] == 404
        assert "Task not found" in result["message"]