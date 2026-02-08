"""
Integration test for AI agent task operations
"""
import pytest
from unittest.mock import patch, MagicMock
from mcp_server import add_task, list_tasks, complete_task, delete_task, update_task


def test_full_task_lifecycle():
    """Test a complete lifecycle of task operations"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock the task object that will be used throughout the lifecycle
        mock_task = MagicMock()
        mock_task.id = "test-task-id"
        mock_task.user_id = "test-user"
        mock_task.title = "Original Task"
        mock_task.description = "Original Description"
        mock_task.completed = False
        mock_task.created_at = "2023-01-01T00:00:00"
        mock_task.updated_at = "2023-01-01T00:00:00"
        
        # Configure the mock session
        mock_session.__enter__.return_value = mock_session
        mock_session.add.return_value = None
        mock_session.commit.return_value = None
        mock_session.refresh.return_value = None
        mock_session.get.return_value = mock_task
        mock_session.delete.return_value = None
        mock_session.exec.return_value.all.return_value = [mock_task]
        
        # Step 1: Add a task
        add_result = add_task(user_id="test-user", title="Original Task", description="Original Description")
        assert add_result["status"] == "success"
        assert add_result["data"]["status"] == "pending"
        
        # Step 2: List tasks
        list_result = list_tasks(user_id="test-user")
        assert list_result["status"] == "success"
        assert len(list_result["data"]["tasks"]) >= 1
        
        # Step 3: Update the task
        update_result = update_task(user_id="test-user", task_id="test-task-id", title="Updated Task")
        assert update_result["status"] == "success"
        assert update_result["data"]["status"] == "updated"
        
        # Step 4: Complete the task
        complete_result = complete_task(user_id="test-user", task_id="test-task-id")
        assert complete_result["status"] == "success"
        assert complete_result["data"]["status"] == "completed"
        
        # Step 5: Delete the task
        delete_result = delete_task(user_id="test-user", task_id="test-task-id")
        assert delete_result["status"] == "success"
        assert delete_result["data"]["status"] == "deleted"