# Quickstart Guide: MCP Tools Server

## Overview
This guide provides instructions for setting up and running the MCP Tools Server application locally.

## Prerequisites
- Python 3.11+
- PostgreSQL (or access to Neon PostgreSQL)
- pip package manager

## Environment Setup

### Backend Environment Variables
Create a `.env` file in the backend directory with the following variables:

```bash
# Database Configuration
DATABASE_URL="postgresql://username:password@localhost:5432/mcp_tools_server"

# Application Configuration
SERVER_HOST="0.0.0.0"
SERVER_PORT=8001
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

### 3. Start the MCP Server
```bash
# In the backend directory, start the MCP server
python mcp_server.py
```

## Running the Application

### 1. Start the MCP Server
Ensure the following service is running:
- PostgreSQL database (or Neon PostgreSQL connection)
- MCP server (on port 8001 by default, configurable via environment variables)

### 2. Access the MCP Tools
The MCP tools will be available for AI agents to call once the server is running.

## Testing the Application

### 1. Unit Tests
```bash
# Backend tests
cd backend
pytest tests/unit/

# MCP tools tests
cd backend
pytest tests/mcp/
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

2. **MCP Server Not Responding**
   - Check that the MCP server is running on the expected port
   - Verify that the AI agent can reach the MCP server
   - Check the MCP server logs for errors

3. **Authentication Problems**
   - Ensure proper user_id validation is implemented
   - Verify that user_id scoping is working correctly
   - Check that unauthorized access attempts are properly rejected

4. **Tool Operation Failures**
   - Verify that all MCP tools are properly implemented
   - Check that input validation is working correctly
   - Review error handling and response formatting