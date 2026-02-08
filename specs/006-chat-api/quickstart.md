# Quickstart Guide: Chat API

## Overview
This guide provides instructions for setting up and running the Chat API application locally.

## Prerequisites
- Python 3.11+
- Node.js 18+ and npm/yarn (for frontend)
- PostgreSQL (or access to Neon PostgreSQL)
- OpenAI API key
- Better Auth account (or self-hosted instance)

## Environment Setup

### Backend Environment Variables
Create a `.env` file in the backend directory with the following variables:

```bash
# Database Configuration
DATABASE_URL="postgresql://username:password@localhost:5432/chat_api"

# OpenAI Configuration
OPENAI_API_KEY="your-openai-api-key-here"

# Better Auth Configuration
BETTER_AUTH_SECRET="your-better-auth-secret"
BETTER_AUTH_URL="http://localhost:8000"  # Your backend URL

# Application Configuration
MCP_SERVER_URL="http://localhost:8080"  # MCP server URL