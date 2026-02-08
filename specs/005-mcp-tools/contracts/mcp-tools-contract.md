# API Contract: MCP Tools

## Overview
This document specifies the Model Context Protocol (MCP) tools that the AI agent can call to perform task operations.

## Tool: add_task

### Description
Creates a new task for the specified user.

### Parameters
```json
{
  "user_id": "string (required)",
  "title": "string (required)",
  "description": "string (optional)"
}
```

#### Fields
- `user_id`: The unique identifier of the user for whom the task is being created
- `title`: The title of the task to be created
- `description`: An optional description of the task

### Result
```json
{
  "status": "string",
  "data": {
    "task_id": "string",
    "status": "string",
    "title": "string"
  }
}
```

#### Fields
- `status`: "success" or "error"
- `data.task_id`: The unique identifier of the newly created task
- `data.status`: The status of the task (e.g., "pending", "completed")
- `data.title`: The title of the task

### Error Response
```json
{
  "status": "error",
  "message": "string",
  "code": "integer"
}
```

---

## Tool: list_tasks

### Description
Retrieves a list of tasks for the specified user, optionally filtered by status.

### Parameters
```json
{
  "user_id": "string (required)",
  "status": "string (optional)"
}
```

#### Fields
- `user_id`: The unique identifier of the user whose tasks are being retrieved
- `status`: Optional filter for task status ("all", "pending", "completed"; default: "all")

### Result
```json
{
  "status": "string",
  "data": {
    "tasks": [
      {
        "id": "string",
        "title": "string",
        "description": "string",
        "completed": "boolean",
        "created_at": "string (ISO 8601 datetime)",
        "updated_at": "string (ISO 8601 datetime)"
      }
    ]
  }
}
```

#### Fields
- `status`: "success" or "error"
- `data.tasks`: Array of task objects with their properties

### Error Response
```json
{
  "status": "error",
  "message": "string",
  "code": "integer"
}
```

---

## Tool: complete_task

### Description
Marks a task as completed for the specified user.

### Parameters
```json
{
  "user_id": "string (required)",
  "task_id": "string (required)"
}
```

#### Fields
- `user_id`: The unique identifier of the user who owns the task
- `task_id`: The unique identifier of the task to be marked as completed

### Result
```json
{
  "status": "string",
  "data": {
    "task_id": "string",
    "status": "string"
  }
}
```

#### Fields
- `status`: "success" or "error"
- `data.task_id`: The unique identifier of the task that was updated
- `data.status`: The new status of the task ("completed")

### Error Response
```json
{
  "status": "error",
  "message": "string",
  "code": "integer"
}
```

---

## Tool: delete_task

### Description
Deletes a task for the specified user.

### Parameters
```json
{
  "user_id": "string (required)",
  "task_id": "string (required)"
}
```

#### Fields
- `user_id`: The unique identifier of the user who owns the task
- `task_id`: The unique identifier of the task to be deleted

### Result
```json
{
  "status": "string",
  "data": {
    "task_id": "string",
    "status": "string"
  }
}
```

#### Fields
- `status`: "success" or "error"
- `data.task_id`: The unique identifier of the task that was deleted
- `data.status`: Confirmation of deletion ("deleted")

### Error Response
```json
{
  "status": "error",
  "message": "string",
  "code": "integer"
}
```

---

## Tool: update_task

### Description
Updates the title or description of a task for the specified user.

### Parameters
```json
{
  "user_id": "string (required)",
  "task_id": "string (required)",
  "title": "string (optional)",
  "description": "string (optional)"
}
```

#### Fields
- `user_id`: The unique identifier of the user who owns the task
- `task_id`: The unique identifier of the task to be updated
- `title`: Optional new title for the task
- `description`: Optional new description for the task

### Result
```json
{
  "status": "string",
  "data": {
    "task_id": "string",
    "status": "string"
  }
}
```

#### Fields
- `status`: "success" or "error"
- `data.task_id`: The unique identifier of the task that was updated
- `data.status`: The status of the task after the update

### Error Response
```json
{
  "status": "error",
  "message": "string",
  "code": "integer"
}
```