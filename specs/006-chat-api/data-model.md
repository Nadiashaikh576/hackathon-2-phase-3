# Data Model: Chat API

## Overview
This document defines the database schema and data models for the Chat API feature, based on the entities identified in the feature specification.

## Entity Definitions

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

### ToolCall
Represents an MCP tool call made during message processing.

**Fields:**
- id (UUID/Integer): Unique identifier for the tool call
- conversation_id (UUID/Integer): Reference to the conversation where the tool was called
- message_id (UUID/Integer): Reference to the message that triggered the tool call
- tool_name (String): Name of the tool that was called
- arguments (JSON): Arguments passed to the tool
- result (JSON): Result returned by the tool
- created_at (DateTime): Timestamp when the tool call was made

**Validation Rules:**
- conversation_id must exist and be valid
- message_id must exist and be valid
- tool_name must not be empty

**Relationships:**
- Belongs to one Conversation (identified by conversation_id)
- Belongs to one Message (identified by message_id)

## State Transitions

### Conversation State Transitions
- New conversation: `created_at` set to current timestamp
- Active conversation: `updated_at` updated with each new message

### Message State Transitions
- New message: `created_at` set to current timestamp
- Message is immutable after creation (no state changes)

### ToolCall State Transitions
- New tool call: `created_at` set to current timestamp
- Tool call is immutable after creation (no state changes)

## Indexes

### Conversation Table
- Index on `user_id` for efficient user-based queries

### Message Table
- Index on `conversation_id` for retrieving messages in a conversation
- Index on `user_id` for user-based queries
- Composite index on `(conversation_id, created_at)` for chronological message retrieval

### ToolCall Table
- Index on `conversation_id` for retrieving tool calls in a conversation
- Index on `message_id` for linking to specific messages
- Index on `tool_name` for tool usage analytics

## Constraints

### Data Integrity
- Foreign key constraint from Message.conversation_id to Conversation.id (to ensure messages belong to valid conversations)
- Foreign key constraint from Message.user_id to Conversation.user_id (to ensure messages belong to the same user as the conversation)
- Foreign key constraint from ToolCall.conversation_id to Conversation.id (to ensure tool calls belong to valid conversations)
- Foreign key constraint from ToolCall.message_id to Message.id (to ensure tool calls are linked to valid messages)

### Business Logic
- All operations must be scoped to user_id to ensure data isolation
- Prevent direct database access by AI agents (enforced through application layer)