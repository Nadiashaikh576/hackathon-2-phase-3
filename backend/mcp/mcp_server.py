"""
Model Context Protocol (MCP) Server for the AI Todo Chatbot

This server implements the MCP protocol to expose task operations
as callable tools for the AI agent.
"""

import asyncio
from typing import Dict, Any, List
from pydantic import BaseModel
import json
from sqlmodel import Session, create_engine, select
from models import Task, Conversation, Message
from database import get_db_session
import os
from dotenv import load_dotenv

load_dotenv()

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://username:password@localhost:5432/todo_chatbot")
engine = create_engine(DATABASE_URL)


class MCPServer:
    def __init__(self):
        self.tools = {
            "add_task": self.add_task,
            "list_tasks": self.list_tasks,
            "complete_task": self.complete_task,
            "delete_task": self.delete_task,
            "update_task": self.update_task
        }

    async def add_task(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Creates a new task for the specified user.
        
        Args:
            params: Dictionary containing user_id, title, and optional description
            
        Returns:
            Dictionary with task_id, status, and title
        """
        user_id = params.get("user_id")
        title = params.get("title")
        description = params.get("description", None)
        
        if not user_id or not title:
            return {"error": "user_id and title are required parameters"}
        
        try:
            # Create a new task
            task = Task(
                user_id=user_id,
                title=title,
                description=description
            )
            
            with Session(engine) as session:
                session.add(task)
                session.commit()
                session.refresh(task)
                
            return {
                "task_id": task.id,
                "status": "pending",
                "title": task.title
            }
        except Exception as e:
            return {"error": f"Failed to add task: {str(e)}"}

    async def list_tasks(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Retrieves a list of tasks for the specified user, optionally filtered by status.
        
        Args:
            params: Dictionary containing user_id and optional status filter
            
        Returns:
            Dictionary with a list of task objects
        """
        user_id = params.get("user_id")
        status = params.get("status", "all")  # Default to "all"
        
        if not user_id:
            return {"error": "user_id is a required parameter"}
        
        try:
            with Session(engine) as session:
                # Build query based on status filter
                query = select(Task).where(Task.user_id == user_id)
                
                if status == "pending":
                    query = query.where(Task.completed == False)
                elif status == "completed":
                    query = query.where(Task.completed == True)
                # If status is "all", no additional filter needed
                
                tasks = session.exec(query).all()
                
                task_list = []
                for task in tasks:
                    task_list.append({
                        "id": task.id,
                        "title": task.title,
                        "description": task.description,
                        "completed": task.completed,
                        "created_at": task.created_at.isoformat(),
                        "updated_at": task.updated_at.isoformat()
                    })
                    
            return {"tasks": task_list}
        except Exception as e:
            return {"error": f"Failed to list tasks: {str(e)}"}

    async def complete_task(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Marks a task as completed for the specified user.
        
        Args:
            params: Dictionary containing user_id and task_id
            
        Returns:
            Dictionary with task_id and status
        """
        user_id = params.get("user_id")
        task_id = params.get("task_id")
        
        if not user_id or not task_id:
            return {"error": "user_id and task_id are required parameters"}
        
        try:
            with Session(engine) as session:
                # Find the task that belongs to the user
                task = session.exec(
                    select(Task).where(Task.id == task_id, Task.user_id == user_id)
                ).first()
                
                if not task:
                    return {"error": "Task not found or does not belong to user"}
                
                # Update task status
                task.completed = True
                session.add(task)
                session.commit()
                
            return {
                "task_id": task.id,
                "status": "completed"
            }
        except Exception as e:
            return {"error": f"Failed to complete task: {str(e)}"}

    async def delete_task(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Deletes a task for the specified user.
        
        Args:
            params: Dictionary containing user_id and task_id
            
        Returns:
            Dictionary with task_id and status
        """
        user_id = params.get("user_id")
        task_id = params.get("task_id")
        
        if not user_id or not task_id:
            return {"error": "user_id and task_id are required parameters"}
        
        try:
            with Session(engine) as session:
                # Find the task that belongs to the user
                task = session.exec(
                    select(Task).where(Task.id == task_id, Task.user_id == user_id)
                ).first()
                
                if not task:
                    return {"error": "Task not found or does not belong to user"}
                
                # Delete the task
                session.delete(task)
                session.commit()
                
            return {
                "task_id": task_id,
                "status": "deleted"
            }
        except Exception as e:
            return {"error": f"Failed to delete task: {str(e)}"}

    async def update_task(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Updates the title or description of a task for the specified user.
        
        Args:
            params: Dictionary containing user_id, task_id, and optional title/description
            
        Returns:
            Dictionary with task_id and status
        """
        user_id = params.get("user_id")
        task_id = params.get("task_id")
        title = params.get("title")
        description = params.get("description")
        
        if not user_id or not task_id:
            return {"error": "user_id and task_id are required parameters"}
        
        if title is None and description is None:
            return {"error": "At least one of title or description must be provided"}
        
        try:
            with Session(engine) as session:
                # Find the task that belongs to the user
                task = session.exec(
                    select(Task).where(Task.id == task_id, Task.user_id == user_id)
                ).first()
                
                if not task:
                    return {"error": "Task not found or does not belong to user"}
                
                # Update task properties if provided
                if title is not None:
                    task.title = title
                if description is not None:
                    task.description = description
                    
                task.updated_at = datetime.now()
                session.add(task)
                session.commit()
                
            return {
                "task_id": task.id,
                "status": "updated"
            }
        except Exception as e:
            return {"error": f"Failed to update task: {str(e)}"}


# Import datetime for the update_task method
from datetime import datetime


# Example of how to run the MCP server
# This would typically be integrated with an MCP-compliant server framework
async def run_mcp_server():
    server = MCPServer()
    
    # Example of calling a tool
    result = await server.add_task({
        "user_id": "user123",
        "title": "Buy groceries",
        "description": "Milk, bread, eggs"
    })
    
    print(f"Add task result: {result}")
    
    # Example of listing tasks
    result = await server.list_tasks({
        "user_id": "user123",
        "status": "all"
    })
    
    print(f"List tasks result: {result}")


if __name__ == "__main__":
    # Run the example
    asyncio.run(run_mcp_server())