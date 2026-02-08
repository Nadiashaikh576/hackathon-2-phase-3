# Data Model: AI Todo Chatbot

## Overview
This document defines the database schema and data models for the AI Todo Chatbot feature, based on the entities identified in the feature specification.

## Entity Definitions

### Task
Represents a user's task with properties and state.

**Fields:**
- id (UUID/Integer): Unique identifier for the task
- user_id (UUID/String): Identifier of the user who owns the task
- title (String): Brief title of the task (required, max 255 chars)
- description (Text): Detailed description of the task (optional)
- completed (Boolean): Status indicating if the task is completed (default: false)
- created_at (DateTime): Timestamp when the task was created
- updated_at (DateTime): Timestamp when the task was last updated

**Validation Rules:**
- user_id must exist and be valid
- title must be between 1-255 characters
- completed must be boolean

**Relationships:**
- Belongs to one user (identified by user_id)

### Conversation
Represents a conversation thread between a user and the AI assistant.

**Fields:**
- id (UUID/Integer): Unique identifier for the conversation
- user_id (UUID/String): Identifier of the user who owns the conversation
- created_at (DateTime): Timestamp when the conversation was started
- updated_at (DateTime): Timestamp when the conversation was last updated

**Validation Rules:**
- user_id must exist and be valid

**Relationships:**
- Belongs to one user (identified by user_id)
- Has many Messages

### Message
Represents individual messages in a conversation between user and AI.

**Fields:**
- id (UUID/Integer): Unique identifier for the message
- user_id (UUID/String): Identifier of the user who initiated the conversation
- conversation_id (UUID/Integer): Reference to the conversation this message belongs to
- role (String): Role of the message sender ('user' or 'assistant')
- content (Text): Content of the message
- created_at (DateTime): Timestamp when the message was created

**Validation Rules:**
- user_id must exist and be valid
- conversation_id must exist and be valid
- role must be either 'user' or 'assistant'
- content must not be empty

**Relationships:**
- Belongs to one Conversation (identified by conversation_id)
- Belongs to one user (identified by user_id)

## State Transitions

### Task State Transitions
- New task: `completed` starts as `false`
- Complete task: `completed` changes from `false` to `true`
- Update task: `title`, `description`, or `updated_at` changes

### Conversation State Transitions
- New conversation: `created_at` set to current timestamp
- Active conversation: `updated_at` updated with each new message

## Indexes

### Task Table
- Index on `user_id` for efficient user-based queries
- Index on `completed` for filtering completed/incomplete tasks
- Composite index on `(user_id, completed)` for combined filtering

### Conversation Table
- Index on `user_id` for efficient user-based queries

### Message Table
- Index on `conversation_id` for retrieving messages in a conversation
- Index on `user_id` for user-based queries
- Composite index on `(conversation_id, created_at)` for chronological message retrieval

## Constraints

### Data Integrity
- Foreign key constraint from Message.conversation_id to Conversation.id
- Foreign key constraint from Message.user_id to Conversation.user_id (to ensure messages belong to the same user as the conversation)
- Foreign key constraint from Task.user_id to ensure tasks belong to valid users

### Business Logic
- All operations must be scoped to user_id to ensure data isolation
- Prevent direct database access by AI agents (enforced through application layer)