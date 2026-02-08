# Quickstart Guide: AI Todo Chatbot

## Overview
This guide provides instructions for setting up and running the AI Todo Chatbot application locally.

## Prerequisites
- Python 3.11+
- Node.js 18+ and npm/yarn
- PostgreSQL (or access to Neon PostgreSQL)
- OpenAI API key
- Better Auth account (or self-hosted instance)

## Environment Setup

### Backend Environment Variables
Create a `.env` file in the backend directory with the following variables:

```bash
# Database Configuration
DATABASE_URL="postgresql://username:password@localhost:5432/todo_chatbot"

# OpenAI Configuration
OPENAI_API_KEY="your-openai-api-key-here"

# Better Auth Configuration
BETTER_AUTH_SECRET="your-better-auth-secret"
BETTER_AUTH_URL="http://localhost:8000"  # Your backend URL

# Application Configuration
MCP_SERVER_URL="http://localhost:8080"  # MCP server URL
```

### Frontend Environment Variables
Create a `.env` file in the frontend directory with the following variables:

```bash
# Backend API Configuration
REACT_APP_API_BASE_URL="http://localhost:8000"
REACT_APP_BETTER_AUTH_URL="http://localhost:8000"

# ChatKit Configuration (if applicable)
REACT_APP_CHATKIT_CONFIG="..."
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

### 3. Start the MCP Server
```bash
# In one terminal, start the MCP server
python mcp/mcp_server.py
```

### 4. Start the FastAPI Application
```bash
# In another terminal, start the main application
uvicorn main:app --reload --port 8000
```

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
# or
yarn install
```

### 2. Start the Development Server
```bash
npm run dev
# or
yarn dev
```

## Running the Application

### 1. Start All Services
Ensure all the following services are running:
- PostgreSQL database (or Neon PostgreSQL connection)
- MCP server (on port 8080 by default)
- FastAPI backend (on port 8000 by default)
- Frontend development server (on port 3000 by default)

### 2. Access the Application
Open your browser and navigate to `http://localhost:3000` to access the chat interface.

### 3. Authentication
- Register a new account or sign in using the Better Auth integration
- Once authenticated, you'll be able to interact with the AI Todo Chatbot

## Testing the Application

### 1. Unit Tests
```bash
# Backend tests
cd backend
pytest tests/unit/

# Frontend tests
cd frontend
npm run test
```

### 2. Integration Tests
```bash
# Backend integration tests
cd backend
pytest tests/integration/
```

### 3. End-to-End Tests
```bash
# Run the full application and test the complete flow
# This would typically involve sending requests to the API and verifying the responses
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Verify your DATABASE_URL is correct
   - Ensure PostgreSQL is running and accessible
   - Run migrations if the database schema is outdated

2. **MCP Server Not Responding**
   - Check that the MCP server is running on the expected port
   - Verify that the AI agent can reach the MCP server
   - Check the MCP server logs for errors

3. **Authentication Problems**
   - Ensure the Better Auth service is properly configured
   - Verify JWT token handling in the backend
   - Check that user_id scoping is working correctly

4. **AI Agent Not Calling Tools**
   - Verify that the tools are properly registered with the AI agent
   - Check that the AI agent has the correct permissions to call tools
   - Review the AI agent's configuration and instructions