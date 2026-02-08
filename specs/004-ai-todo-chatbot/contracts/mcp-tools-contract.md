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
  "task_id": "string",
  "status": "string",
  "title": "string"
}
```

#### Fields
- `task_id`: The unique identifier of the newly created task
- `status`: The status of the task (e.g., "pending", "completed")
- `title`: The title of the task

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
```

#### Fields
- `tasks`: Array of task objects with their properties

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
  "task_id": "string",
  "status": "string"
}
```

#### Fields
- `task_id`: The unique identifier of the task that was updated
- `status`: The new status of the task ("completed")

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
  "task_id": "string",
  "status": "string"
}
```

#### Fields
- `task_id`: The unique identifier of the task that was deleted
- `status`: Confirmation of deletion ("deleted")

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
  "task_id": "string",
  "status": "string"
}
```

#### Fields
- `task_id`: The unique identifier of the task that was updated
- `status`: The status of the task after the update