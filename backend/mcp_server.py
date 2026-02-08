from mcp import Server
from db import SessionLocal
from models import Task
from sqlmodel import select
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

server = Server("todo-mcp")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@server.tool
def add_task(user_id: str, title: str, description: str = None):
    """
    Creates a new task for the specified user.
    
    Args:
        user_id (str): The unique identifier of the user for whom the task is being created
        title (str): The title of the task to be created
        description (str, optional): An optional description of the task
    
    Returns:
        dict: Standard response format with status and data
    """
    logger.info(f"add_task called with user_id: {user_id}, title: {title}")
    
    # Validate inputs
    if not user_id or not title:
        logger.error("Missing required parameters for add_task")
        return {
            "status": "error",
            "message": "user_id and title are required parameters",
            "code": 400
        }
    
    try:
        with next(get_db()) as db:
            task = Task(user_id=user_id, title=title, description=description)
            db.add(task)
            db.commit()
            db.refresh(task)
            
            result = {
                "status": "success",
                "data": {
                    "task_id": task.id,
                    "status": "pending",
                    "title": task.title
                }
            }
            
            logger.info(f"Task created successfully with ID: {task.id}")
            return result
    except Exception as e:
        logger.error(f"Error creating task: {str(e)}")
        return {
            "status": "error",
            "message": f"Failed to create task: {str(e)}",
            "code": 500
        }

@server.tool
def list_tasks(user_id: str, status: str = "all"):
    """
    Retrieves a list of tasks for the specified user, optionally filtered by status.
    
    Args:
        user_id (str): The unique identifier of the user whose tasks are being retrieved
        status (str, optional): Optional filter for task status ("all", "pending", "completed"; default: "all")
    
    Returns:
        dict: Standard response format with status and data containing tasks
    """
    logger.info(f"list_tasks called with user_id: {user_id}, status: {status}")
    
    # Validate inputs
    if not user_id:
        logger.error("Missing user_id parameter for list_tasks")
        return {
            "status": "error",
            "message": "user_id is a required parameter",
            "code": 400
        }
    
    try:
        with next(get_db()) as db:
            query = select(Task).where(Task.user_id == user_id)
            tasks = db.exec(query).all()

            # Filter by status if specified
            if status == "pending":
                tasks = [t for t in tasks if not t.completed]
            elif status == "completed":
                tasks = [t for t in tasks if t.completed]

            # Format tasks for response
            task_list = []
            for task in tasks:
                task_list.append({
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed,
                    "created_at": task.created_at.isoformat() if task.created_at else None,
                    "updated_at": task.updated_at.isoformat() if task.updated_at else None
                })

            result = {
                "status": "success",
                "data": {
                    "tasks": task_list
                }
            }
            
            logger.info(f"Retrieved {len(task_list)} tasks for user {user_id}")
            return result
    except Exception as e:
        logger.error(f"Error listing tasks: {str(e)}")
        return {
            "status": "error",
            "message": f"Failed to list tasks: {str(e)}",
            "code": 500
        }

@server.tool
def complete_task(user_id: str, task_id: str):
    """
    Marks a task as completed for the specified user.
    
    Args:
        user_id (str): The unique identifier of the user who owns the task
        task_id (str): The unique identifier of the task to be marked as completed
    
    Returns:
        dict: Standard response format with status and data
    """
    logger.info(f"complete_task called with user_id: {user_id}, task_id: {task_id}")
    
    # Validate inputs
    if not user_id or not task_id:
        logger.error("Missing required parameters for complete_task")
        return {
            "status": "error",
            "message": "user_id and task_id are required parameters",
            "code": 400
        }
    
    try:
        with next(get_db()) as db:
            task = db.get(Task, task_id)
            
            # Verify task exists and belongs to user
            if not task or task.user_id != user_id:
                logger.warning(f"Task {task_id} not found or doesn't belong to user {user_id}")
                return {
                    "status": "error",
                    "message": "Task not found",
                    "code": 404
                }
            
            task.completed = True
            db.commit()
            
            result = {
                "status": "success",
                "data": {
                    "task_id": task.id,
                    "status": "completed"
                }
            }
            
            logger.info(f"Task {task_id} marked as completed for user {user_id}")
            return result
    except Exception as e:
        logger.error(f"Error completing task: {str(e)}")
        return {
            "status": "error",
            "message": f"Failed to complete task: {str(e)}",
            "code": 500
        }

@server.tool
def delete_task(user_id: str, task_id: str):
    """
    Deletes a task for the specified user.
    
    Args:
        user_id (str): The unique identifier of the user who owns the task
        task_id (str): The unique identifier of the task to be deleted
    
    Returns:
        dict: Standard response format with status and data
    """
    logger.info(f"delete_task called with user_id: {user_id}, task_id: {task_id}")
    
    # Validate inputs
    if not user_id or not task_id:
        logger.error("Missing required parameters for delete_task")
        return {
            "status": "error",
            "message": "user_id and task_id are required parameters",
            "code": 400
        }
    
    try:
        with next(get_db()) as db:
            task = db.get(Task, task_id)
            
            # Verify task exists and belongs to user
            if not task or task.user_id != user_id:
                logger.warning(f"Task {task_id} not found or doesn't belong to user {user_id}")
                return {
                    "status": "error",
                    "message": "Task not found",
                    "code": 404
                }
            
            db.delete(task)
            db.commit()
            
            result = {
                "status": "success",
                "data": {
                    "task_id": task.id,
                    "status": "deleted"
                }
            }
            
            logger.info(f"Task {task_id} deleted for user {user_id}")
            return result
    except Exception as e:
        logger.error(f"Error deleting task: {str(e)}")
        return {
            "status": "error",
            "message": f"Failed to delete task: {str(e)}",
            "code": 500
        }

@server.tool
def update_task(user_id: str, task_id: str, title: str = None, description: str = None):
    """
    Updates the title or description of a task for the specified user.
    
    Args:
        user_id (str): The unique identifier of the user who owns the task
        task_id (str): The unique identifier of the task to be updated
        title (str, optional): Optional new title for the task
        description (str, optional): Optional new description for the task
    
    Returns:
        dict: Standard response format with status and data
    """
    logger.info(f"update_task called with user_id: {user_id}, task_id: {task_id}")
    
    # Validate inputs
    if not user_id or not task_id:
        logger.error("Missing required parameters for update_task")
        return {
            "status": "error",
            "message": "user_id and task_id are required parameters",
            "code": 400
        }
    
    if title is None and description is None:
        logger.error("At least one of title or description must be provided for update_task")
        return {
            "status": "error",
            "message": "At least one of title or description must be provided",
            "code": 400
        }
    
    try:
        with next(get_db()) as db:
            task = db.get(Task, task_id)
            
            # Verify task exists and belongs to user
            if not task or task.user_id != user_id:
                logger.warning(f"Task {task_id} not found or doesn't belong to user {user_id}")
                return {
                    "status": "error",
                    "message": "Task not found",
                    "code": 404
                }
            
            # Update task properties if provided
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description

            db.commit()
            
            result = {
                "status": "success",
                "data": {
                    "task_id": task.id,
                    "status": "updated",
                    "title": task.title
                }
            }
            
            logger.info(f"Task {task_id} updated for user {user_id}")
            return result
    except Exception as e:
        logger.error(f"Error updating task: {str(e)}")
        return {
            "status": "error",
            "message": f"Failed to update task: {str(e)}",
            "code": 500
        }