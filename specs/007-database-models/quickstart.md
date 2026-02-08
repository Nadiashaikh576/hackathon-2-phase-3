# Quickstart Guide: Database Models

## Overview
This guide provides instructions for setting up and running the database models for the AI Todo Chatbot application locally.

## Prerequisites
- Python 3.11+
- PostgreSQL (or access to Neon PostgreSQL)
- pip package manager

## Environment Setup

### Backend Environment Variables
Create a `.env` file in the backend directory with the following variables:

```bash
# Database Configuration
DATABASE_URL="postgresql://username:password@localhost:5432/todo_chatbot_db"

# Application Configuration
SERVER_HOST="0.0.0.0"
SERVER_PORT=8000
LOG_LEVEL="info"
```

## Backend Setup

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Set Up Database
```bash
# Run database migrations
python -m alembic upgrade head

# Or initialize the database tables directly
python init_db.py
```

### 3. Initialize Database Models
```bash
# In the backend directory, create the necessary tables
python -c "from models import create_tables; create_tables()"
```

## Database Schema

### Tables

#### tasks
- id: INTEGER (PK, Auto-increment)
- user_id: TEXT (Indexed)
- title: TEXT (Required)
- description: TEXT (Optional)
- completed: BOOLEAN (Default: false)
- created_at: TIMESTAMP (Auto)
- updated_at: TIMESTAMP (Auto)

#### conversations
- id: INTEGER (PK, Auto-increment)
- user_id: TEXT (Indexed)
- created_at: TIMESTAMP (Auto)
- updated_at: TIMESTAMP (Auto)

#### messages
- id: INTEGER (PK, Auto-increment)
- user_id: TEXT (Indexed)
- conversation_id: INTEGER (FK → conversations.id)
- role: TEXT ("user" or "assistant")
- content: TEXT (Message text)
- created_at: TIMESTAMP (Auto)

### Relationships
- Conversation → Messages: One-to-Many
- User → Tasks: One-to-Many

## Running the Application

### 1. Start the Backend Server
Ensure the following services are running:
- PostgreSQL database (or Neon PostgreSQL connection)
- Backend server (on port 8000 by default, configurable via environment variables)

### 2. Access the Application
The database models will be available for the application to use once the server is running.

## Testing the Database Models

### 1. Unit Tests
```bash
# Backend tests
cd backend
pytest tests/unit/

# Model-specific tests
cd backend
pytest tests/unit/test_models.py
```

### 2. Integration Tests
```bash
# Backend integration tests
cd backend
pytest tests/integration/
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Verify your DATABASE_URL is correct
   - Ensure PostgreSQL is running and accessible
   - Run migrations if the database schema is outdated

2. **Model Creation Issues**
   - Check that all required fields are provided when creating records
   - Verify that foreign key relationships are properly maintained
   - Ensure user_id scoping is working correctly for data isolation

3. **Index Performance Issues**
   - Verify that indexes are created on user_id fields for efficient queries
   - Check that conversation_id is indexed in the messages table for efficient retrieval

4. **Timestamp Issues**
   - Ensure that created_at and updated_at fields are automatically populated
   - Verify that timestamps are in the correct timezone/format