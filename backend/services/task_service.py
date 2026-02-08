from sqlmodel import Session, select
from typing import List
import logging
from ..models import Task

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_task(session: Session, user_id: str, title: str, description: str = None) -> Task:
    """
    Create a new task for the specified user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user for whom the task is being created
        title: The title of the task to be created
        description: An optional description of the task
    
    Returns:
        Task: The created task object
    """
    logger.info(f"Creating task for user {user_id} with title: {title}")
    
    # Validate inputs
    if not user_id or not title:
        logger.error("Missing required parameters for create_task")
        raise ValueError("user_id and title are required parameters")
    
    task = Task(user_id=user_id, title=title, description=description)
    session.add(task)
    session.commit()
    session.refresh(task)
    
    logger.info(f"Task created successfully with ID: {task.id}")
    return task


def get_tasks(session: Session, user_id: str, completed: bool = None) -> List[Task]:
    """
    Retrieve a list of tasks for the specified user, optionally filtered by completion status.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user whose tasks are being retrieved
        completed: Optional filter for task completion status (None=all, True=completed, False=not completed)
    
    Returns:
        List[Task]: List of tasks matching the criteria
    """
    logger.info(f"Getting tasks for user {user_id}, completed={completed}")
    
    # Validate inputs
    if not user_id:
        logger.error("Missing user_id parameter for get_tasks")
        raise ValueError("user_id is a required parameter")
    
    query = select(Task).where(Task.user_id == user_id)
    
    if completed is not None:
        query = query.where(Task.completed == completed)
    
    tasks = session.exec(query).all()
    
    logger.info(f"Retrieved {len(tasks)} tasks for user {user_id}")
    return tasks


def update_task(session: Session, user_id: str, task_id: str, title: str = None, description: str = None, completed: bool = None) -> Task:
    """
    Update the title, description, or completion status of a task for the specified user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user who owns the task
        task_id: The unique identifier of the task to be updated
        title: Optional new title for the task
        description: Optional new description for the task
        completed: Optional new completion status for the task
    
    Returns:
        Task: The updated task object
    """
    logger.info(f"Updating task {task_id} for user {user_id}")
    
    # Validate inputs
    if not user_id or not task_id:
        logger.error("Missing required parameters for update_task")
        raise ValueError("user_id and task_id are required parameters")
    
    if title is None and description is None and completed is None:
        logger.error("At least one field must be provided for update_task")
        raise ValueError("At least one of title, description, or completed must be provided")
    
    task = session.get(Task, task_id)
    
    # Verify task exists and belongs to user
    if not task or task.user_id != user_id:
        logger.warning(f"Task {task_id} not found or doesn't belong to user {user_id}")
        raise ValueError("Task not found or access denied")
    
    # Update task properties if provided
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if completed is not None:
        task.completed = completed

    session.add(task)
    session.commit()
    session.refresh(task)
    
    logger.info(f"Task {task_id} updated for user {user_id}")
    return task


def delete_task(session: Session, user_id: str, task_id: str) -> bool:
    """
    Delete a task for the specified user.
    
    Args:
        session: Database session
        user_id: The unique identifier of the user who owns the task
        task_id: The unique identifier of the task to be deleted
    
    Returns:
        bool: True if task was deleted, False otherwise
    """
    logger.info(f"Deleting task {task_id} for user {user_id}")
    
    # Validate inputs
    if not user_id or not task_id:
        logger.error("Missing required parameters for delete_task")
        raise ValueError("user_id and task_id are required parameters")
    
    task = session.get(Task, task_id)
    
    # Verify task exists and belongs to user
    if not task or task.user_id != user_id:
        logger.warning(f"Task {task_id} not found or doesn't belong to user {user_id}")
        return False
    
    session.delete(task)
    session.commit()
    
    logger.info(f"Task {task_id} deleted for user {user_id}")
    return True