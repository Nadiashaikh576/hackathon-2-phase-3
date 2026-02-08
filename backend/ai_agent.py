from openai import OpenAI
from sqlmodel import Session
from typing import Tuple, List, Dict, Any
import json
import os
from dotenv import load_dotenv

from models import Message, Conversation, ToolCall, Task

load_dotenv()

class TodoAgent:
    def __init__(self, db_session: Session):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.db = db_session

    def process_message(self, user_id: str, conversation_id: str, message: str) -> Tuple[str, List[dict]]:
        """
        Process a user message and return the AI response along with any tool calls made.
        """
        # Retrieve conversation history
        conversation_history = self._get_conversation_history(conversation_id, user_id)

        # Prepare messages for the AI
        ai_messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant that manages tasks for users. "
                           "You can add, list, complete, delete, and update tasks. "
                           "Always use the provided tools to perform these operations. "
                           "Never directly access the database."
            }
        ]

        # Add conversation history
        for msg in conversation_history:
            ai_messages.append({
                "role": msg.role,
                "content": msg.content
            })

        # Add the current user message
        ai_messages.append({
            "role": "user",
            "content": message
        })

        # Define available tools
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "add_task",
                    "description": "Create a new task for the user",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string"},
                            "title": {"type": "string", "description": "The title of the task"},
                            "description": {"type": "string", "description": "Optional description of the task"}
                        },
                        "required": ["user_id", "title"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_tasks",
                    "description": "Retrieve a list of tasks for the user",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string"},
                            "status": {"type": "string", "enum": ["all", "pending", "completed"], "default": "all"}
                        },
                        "required": ["user_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "complete_task",
                    "description": "Mark a task as completed",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string"},
                            "task_id": {"type": "string", "description": "The ID of the task to complete"}
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_task",
                    "description": "Delete a task",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string"},
                            "task_id": {"type": "string", "description": "The ID of the task to delete"}
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "update_task",
                    "description": "Update the title or description of a task",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string"},
                            "task_id": {"type": "string", "description": "The ID of the task to update"},
                            "title": {"type": "string", "description": "New title for the task (optional)"},
                            "description": {"type": "string", "description": "New description for the task (optional)"}
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            }
        ]

        # Call the OpenAI API with tools
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",  # Or gpt-4 if available
            messages=ai_messages,
            tools=tools,
            tool_choice="auto"
        )

        # Process the response
        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls

        tool_results = []

        if tool_calls:
            # Execute the tool calls
            for tool_call in tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)

                # Execute the appropriate function
                if function_name == "add_task":
                    result = self._add_task(**function_args)
                elif function_name == "list_tasks":
                    result = self._list_tasks(**function_args)
                elif function_name == "complete_task":
                    result = self._complete_task(**function_args)
                elif function_name == "delete_task":
                    result = self._delete_task(**function_args)
                elif function_name == "update_task":
                    result = self._update_task(**function_args)
                else:
                    result = {"error": f"Unknown function: {function_name}"}

                tool_results.append({
                    "tool_name": function_name,
                    "arguments": function_args,
                    "result": result
                })

                # Add the tool result to the messages for the next API call
                ai_messages.append({
                    "role": "tool",
                    "content": json.dumps(result),
                    "tool_call_id": tool_call.id
                })

            # Get the final response from the AI after processing tools
            final_response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=ai_messages
            )
            final_content = final_response.choices[0].message.content
        else:
            # No tools were called, just return the AI's response
            final_content = response_message.content
            tool_results = []

        return final_content, tool_results

    def _get_conversation_history(self, conversation_id: str, user_id: str) -> List[Message]:
        """Retrieve the conversation history for a given conversation."""
        messages = self.db.query(Message).filter(
            Message.conversation_id == conversation_id,
            Message.user_id == user_id
        ).order_by(Message.created_at.asc()).all()
        return messages

    def _add_task(self, user_id: str, title: str, description: str = None) -> dict:
        """Add a new task to the database."""
        try:
            # Create a new task record
            task = Task(
                user_id=user_id,
                title=title,
                description=description,
                completed=False
            )
            
            self.db.add(task)
            self.db.commit()
            self.db.refresh(task)
            
            return {
                "task_id": task.id,
                "status": "pending",
                "title": task.title,
                "description": task.description
            }
        except Exception as e:
            self.db.rollback()
            return {"error": f"Failed to add task: {str(e)}"}

    def _list_tasks(self, user_id: str, status: str = "all") -> dict:
        """List tasks for a user, optionally filtered by status."""
        try:
            query = self.db.query(Task).filter(Task.user_id == user_id)
            
            if status == "pending":
                query = query.filter(Task.completed == False)
            elif status == "completed":
                query = query.filter(Task.completed == True)
            
            tasks = query.all()
            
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
                
            return {"tasks": task_list}
        except Exception as e:
            return {"error": f"Failed to list tasks: {str(e)}"}

    def _complete_task(self, user_id: str, task_id: str) -> dict:
        """Mark a task as completed."""
        try:
            # Find the task for the specific user
            task = self.db.query(Task).filter(
                Task.id == task_id,
                Task.user_id == user_id
            ).first()
            
            if not task:
                return {"error": "Task not found or access denied"}
            
            # Update the task to completed
            task.completed = True
            self.db.add(task)
            self.db.commit()
            self.db.refresh(task)
            
            return {
                "task_id": task.id,
                "status": "completed",
                "title": task.title
            }
        except Exception as e:
            self.db.rollback()
            return {"error": f"Failed to complete task: {str(e)}"}

    def _delete_task(self, user_id: str, task_id: str) -> dict:
        """Delete a task."""
        try:
            # Find the task for the specific user
            task = self.db.query(Task).filter(
                Task.id == task_id,
                Task.user_id == user_id
            ).first()
            
            if not task:
                return {"error": "Task not found or access denied"}
            
            # Delete the task
            self.db.delete(task)
            self.db.commit()
            
            return {
                "task_id": task_id,
                "status": "deleted"
            }
        except Exception as e:
            self.db.rollback()
            return {"error": f"Failed to delete task: {str(e)}"}

    def _update_task(self, user_id: str, task_id: str, title: str = None, description: str = None) -> dict:
        """Update a task's title or description."""
        try:
            # Find the task for the specific user
            task = self.db.query(Task).filter(
                Task.id == task_id,
                Task.user_id == user_id
            ).first()
            
            if not task:
                return {"error": "Task not found or access denied"}
            
            # Update the task properties if provided
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
                
            self.db.add(task)
            self.db.commit()
            self.db.refresh(task)
            
            return {
                "task_id": task.id,
                "status": "updated",
                "title": task.title,
                "description": task.description
            }
        except Exception as e:
            self.db.rollback()
            return {"error": f"Failed to update task: {str(e)}"}


def run_agent(user_id: str, history: List[Message], message: str) -> dict:
    """
    Run the AI agent to process a message and return the response.
    This connects to the OpenAI API and uses the agent instance.
    """
    # Create a new agent instance for this request
    # In a real implementation, we'd pass the database session
    # For now, we'll create a mock session
    from sqlmodel import Session
    from db import engine

    with Session(engine) as db:
        agent = TodoAgent(db)
        response, tool_calls = agent.process_message(user_id, history[-1].conversation_id if history else "", message)

        return {
            "response": response,
            "tool_calls": tool_calls
        }