# API Contract: Chat Endpoint

## Overview
This document specifies the API contract for the chat endpoint that connects the frontend to the AI agent.

## Endpoint: POST /api/{user_id}/chat

### Description
Handles chat messages from the user and returns responses from the AI agent. The AI agent processes the message and may call MCP tools to perform task operations.

### Path Parameters
- `user_id` (string, required): The unique identifier of the authenticated user

### Request Body
```json
{
  "conversation_id": "string (optional)",
  "message": "string (required)"
}
```

#### Fields
- `conversation_id`: Unique identifier for the conversation. If not provided, a new conversation will be created.
- `message`: The message content from the user to be processed by the AI agent.

### Response
```json
{
  "conversation_id": "string",
  "response": "string",
  "tool_calls": [
    {
      "tool_name": "string",
      "arguments": "object",
      "result": "object"
    }
  ]
}
```

#### Fields
- `conversation_id`: The identifier for the conversation (either the provided one or newly created)
- `response`: The AI agent's response to the user's message
- `tool_calls`: Array of tools called by the AI agent during processing, including their arguments and results

### HTTP Status Codes
- `200 OK`: Successfully processed the message and returned a response
- `400 Bad Request`: Invalid request format or missing required fields
- `401 Unauthorized`: User authentication failed
- `403 Forbidden`: User is not authorized to access this conversation
- `500 Internal Server Error`: Unexpected server error during processing

### Authentication
- JWT token must be provided in the Authorization header: `Authorization: Bearer <jwt_token>`
- The user_id in the token must match the user_id in the path parameter

### Example Request
```http
POST /api/123e4567-e89b-12d3-a456-426614174000/chat
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "conversation_id": "abc123",
  "message": "Add a task to buy groceries"
}
```

### Example Response
```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "conversation_id": "abc123",
  "response": "I've added the task 'buy groceries' for you.",
  "tool_calls": [
    {
      "tool_name": "add_task",
      "arguments": {
        "user_id": "123e4567-e89b-12d3-a456-426614174000",
        "title": "buy groceries"
      },
      "result": {
        "task_id": "def456",
        "status": "pending",
        "title": "buy groceries"
      }
    }
  ]
}
```

### Error Responses
#### 400 Bad Request
```json
{
  "error": "Invalid request format",
  "details": "Message field is required"
}
```

#### 401 Unauthorized
```json
{
  "error": "Authentication required",
  "details": "Valid JWT token must be provided"
}
```

#### 403 Forbidden
```json
{
  "error": "Access denied",
  "details": "User is not authorized to access this conversation"
}
```

#### 500 Internal Server Error
```json
{
  "error": "Internal server error",
  "details": "An unexpected error occurred during processing"
}
```