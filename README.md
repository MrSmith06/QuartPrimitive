# Quart API Server

A simple Quart server for local use that runs with uvicorn in async mode. The server provides an API to execute functions from specified projects.

## Features

- Test GET endpoint at `/test`
- Main POST endpoint at `/execute` for function execution
- Asynchronous POST endpoint at `/run` for non-blocking function execution
- API key authentication (UUID4) from .env file
- Dynamic function execution based on project and function names
- Error handling for various scenarios

## Installation

1. Clone the repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file with your API key:
   ```
   API_KEY=550e8400-e29b-41d4-a716-446655440000
   ```

## Running the Server

Run the server with:

```
python main.py
```

This will start the server at `http://127.0.0.1:8000`.

## API Endpoints

### GET /test

A simple test endpoint to check if the server is running.

**Response:**
```json
{
  "status": "ok",
  "message": "Server is running"
}
```

### POST /execute

Execute a function from a specified project and return the result.

**Request Body:**
```json
{
  "api_key": "550e8400-e29b-41d4-a716-446655440000",
  "project": "craft_world",
  "function": "get_uuid",
  "args": [],  // optional
  "kwargs": {}  // optional
}
```

**Response:**
```json
{
  "result": "function-result"
}
```

### POST /run

Execute a function from a specified project asynchronously without waiting for the result. This is useful for long-running tasks that don't need to return a result immediately.

**Request Body:**
```json
{
  "api_key": "550e8400-e29b-41d4-a716-446655440000",
  "project": "craft_world",
  "function": "get_uuid",
  "args": [],  // optional
  "kwargs": {}  // optional
}
```

**Response:**
```json
{
  "status": "ok",
  "message": "Task started"
}
```

## Testing the API

A test script is provided to demonstrate how to use the API:

```
python test_api.py
```

This script tests:
- The GET /test endpoint
- Various functions from the craft_world project using the /execute endpoint
- Asynchronous function execution using the /run endpoint
- Function execution with arguments
- Authentication with an invalid API key

## Available Functions

Currently, the server supports the following functions from the craft_world project:

- `get_uuid`: Creates a UUID with a specified timestamp and sequence
- `get_timeshifted_uuid`: Creates a UUID with a shifted timestamp
- `shift_uuid_seq`: Shifts the sequence part of a UUID
- `get_timestamp`: Returns the current timestamp in milliseconds

## Error Handling

The API returns appropriate HTTP status codes and error messages for various scenarios:

- 401: Invalid API key
- 400: Missing required fields or invalid function
- 404: Project or function not found
- 500: Server error during function execution
