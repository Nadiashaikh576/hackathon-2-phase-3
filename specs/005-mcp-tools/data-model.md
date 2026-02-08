# Data Model: MCP Tools Server

## Overview
This document defines the database schema and data models for the MCP Tools Server feature, based on the entities identified in the feature specification.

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

### User
Represents a system user with unique identifier used for data isolation.

**Fields:**
- id (UUID/String): Unique identifier for the user
- username (String): User's username (optional)
- email (String): User's email address (optional)
- created_at (DateTime): Timestamp when the user was created
- updated_at (DateTime): Timestamp when the user was last updated

**Validation Rules:**
- id must be unique and valid
- email format must be valid if provided

**Relationships:**
- Has many Tasks

## State Transitions

### Task State Transitions
- New task: `completed` starts as `false`
- Complete task: `completed` changes from `false` to `true`
- Update task: `title`, `description`, or `updated_at` changes

## Indexes

### Task Table
- Index on `user_id` for efficient user-based queries
- Index on `completed` for filtering completed/incomplete tasks
- Composite index on `(user_id, completed)` for combined filtering

### User Table
- Index on `email` for efficient lookup (if email is used for identification)

## Constraints

### Data Integrity
- Foreign key constraint from Task.user_id to User.id (to ensure tasks belong to valid users)

### Business Logic
- All operations must be scoped to user_id to ensure data isolation
- Prevent direct database access by AI agents (enforced through application layer)