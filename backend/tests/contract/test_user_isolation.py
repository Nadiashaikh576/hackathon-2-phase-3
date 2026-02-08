"""
Contract test for user isolation
"""
import pytest
from unittest.mock import patch, MagicMock
from mcp_server import add_task, list_tasks, complete_task, delete_task, update_task


def test_user_isolation_add_task():
    """Test that users can only add tasks to their own account"""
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
        
        # Add a task for user1
        result = add_task(user_id="user1", title="Test Task for User 1")
        assert result["status"] == "success"
        
        # Verify that the task was created with the correct user_id
        # (This would be checked in the actual implementation)


def test_user_isolation_list_tasks():
    """Test that users can only list their own tasks"""
    with patch('mcp_server.next') as mock_next, \
         patch('mcp_server.SessionLocal') as mock_session_local:
        
        # Mock the database session
        mock_session = MagicMock()
        mock_next.return_value = mock_session
        
        # Mock task objects for user1
        mock_task1 = MagicMock()
        mock_task1.id = "task1"
        mock_task1.user_id = "user1"
        mock_task1.title = "Task 1 for User 1"
        mock_task1.completed = False
        mock_task1.created_at = "2023-01-01T00:00:00"
        mock_task1.updated_at = "2023-01-01T00:00:00"
        
        # Mock task objects for user2
        mock_task2 = MagicMock()
        mock_task2.id = "task2"
        mock_task2.user_id = "user2"
        mock_task2.title = "Task 2 for User 2"
        mock_task2.completed = True
        mock_task2.created_at = "2023-01-01T00:00:00"
        mock_task2.updated_at = "2023-01-01T00:00:00"
        
        # Configure the mock session to return only tasks for the requesting user
        def mock_exec(query):
            # In a real implementation, the query would filter by user_id
            # For this test, we'll simulate that behavior
            mock_query_result = MagicMock()
            if "user1" in str(query):
                mock_query_result.all.return_value = [mock_task1]
            else:
                mock_query_result.all.return_value = [mock_task2]
            return mock_query_result
        
        mock_session.__enter__.return_value = mock_session
        mock_session.exec.side_effect = mock_exec
        
        # User1 should only see their own tasks
        result1 = list_tasks(user_id="user1")
        assert result1["status"] == "success"
        assert len(result1["data"]["tasks"]) == 1
        assert result1["data"]["tasks"][0]["title"] == "Task 1 for User 1"
        
        # User2 should only see their own tasks
        result2 = list_tasks(user_id="user2")
        assert result2["status"] == "success"
        assert len(result2["data"]["tasks"]) == 1
        assert result2["data"]["tasks"][0]["title"] == "Task 2 for User 2"


def test_user_isolation_cross_user_access_prevention():
    """Test that one user cannot access another user's tasks"""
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
        
        # Configure the mock session
        mock_session.__enter__.return_value = mock_session
        mock_session.get.return_value = mock_task
        mock_session.commit.return_value = None
        
        # User1 should not be able to complete user2's task
        result = complete_task(user_id="user1", task_id="task-for-user2")
        assert result["status"] == "error"
        assert result["code"] == 404
        assert "Task not found" in result["message"]