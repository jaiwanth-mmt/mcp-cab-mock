# MCP Cab Booking System

A cab booking system built with MCP (Model Context Protocol) client-server architecture.

## Quick Links

- **[Setup Guide](SETUP.md)** - Installation and configuration
- **[Quick Start](QUICKSTART.md)** - Get started in 5 minutes
- **[Architecture](ARCHITECTURE.md)** - Technical architecture details
- **[Workflow](WORKFLOW.md)** - Visual workflow diagrams
- **[Index](INDEX.md)** - Complete documentation index

## What This Does

This system allows users to book cabs using natural language queries. The LLM (Azure OpenAI) automatically understands user intent and calls the appropriate tools to:
- Book cabs from source to destination
- Retrieve booking history
- Cancel existing bookings

All bookings are stored in MongoDB and can be queried anytime.

## Architecture

### MCP Server (`mcp_server.py`)
Exposes tools for cab booking operations:
- `book_cab`: Book a cab from source to destination
- `get_user_bookings`: Retrieve all bookings for a user
- `cancel_booking`: Cancel an existing booking

### MCP Client (`mcp_client.py`)
CLI application that connects to the MCP server and processes user queries using Azure OpenAI.

### API Server (`api_server.py`)
FastAPI-based REST API that provides HTTP endpoints for the cab booking system.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file with:

```
AZURE_OPENAI_KEY=your_key
AZURE_OPENAI_ENDPOINT=your_endpoint
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
AZURE_OPENAI_API_VERSION=2025-01-01-preview
MONGO_URI=your_mongodb_uri
```

### 3. Database Setup

The system uses MongoDB with the following collections:
- `bookings`: Stores all cab bookings

## Usage

### Option 1: CLI Client

Run the interactive CLI client:

```bash
python mcp_client.py
```

Example interactions:
```
Enter your user ID: john_doe

You: Book a cab from Mumbai to Pune on 2026-02-15
Assistant: Your cab has been booked successfully! Booking ID: abc-123-def-456
Your cab from Mumbai to Pune is confirmed for 2026-02-15.

You: Show me my bookings
Assistant: You have 1 booking:
1. Mumbai to Pune on 2026-02-15 (CONFIRMED) - Booking ID: abc-123-def-456

You: I need an SUV from Delhi to Jaipur on March 1st
Assistant: Your SUV has been booked! Booking ID: xyz-789-ghi-012
Your cab from Delhi to Jaipur is confirmed for 2026-03-01.

You: What are all my bookings?
Assistant: You have 2 bookings:
1. Mumbai to Pune on 2026-02-15 (CONFIRMED)
2. Delhi to Jaipur on 2026-03-01 (CONFIRMED)

You: Cancel booking abc-123-def-456
Assistant: Your booking has been cancelled successfully.
```

### Option 2: API Server

Start the API server:

```bash
uvicorn api_server:app --reload
```

Make requests to the API:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "message": "Book a cab from Delhi to Agra on 2026-03-01"
  }'
```

## How It Works

1. User sends a query (via CLI or API)
2. The client forwards the query to Azure OpenAI with available MCP tools
3. Azure OpenAI determines which tool to call based on the query
4. The client executes the tool via the MCP server
5. The MCP server performs the database operation
6. Results are sent back to Azure OpenAI for natural language response
7. Final response is returned to the user

## Database Schema

### Bookings Collection

```json
{
  "_id": "uuid",
  "user_id": "string",
  "source": "string",
  "destination": "string",
  "date": "string",
  "cab_type": "string",
  "status": "CONFIRMED|CANCELLED",
  "created_at": "ISO timestamp",
  "cancelled_at": "ISO timestamp (optional)"
}
```

## Features

- Natural language cab booking
- View booking history
- Cancel bookings
- User-specific booking management
- RESTful API support
- Interactive CLI interface
