# FastAPI Streaming API Demo

A demonstration of various streaming capabilities in FastAPI.

## Features

- **Text Streaming**: Stream text responses word by word or line by line
- **Server-Sent Events (SSE)**: Real-time event streaming to clients
- **File Streaming**: Stream large files without loading into memory
- **Async Generator Streaming**: Stream data from async generators

## Installation

```bash
pip install fastapi uvicorn
```

## Run the Server

```bash
cd fastapi-streaming-demo
uvicorn main:app --reload
```

## API Endpoints

### 1. Text Streaming
- **URL**: `GET /stream/text`
- **Description**: Streams a countdown from 10 to 1
- **Test**: `curl http://localhost:8000/stream/text`

### 2. Server-Sent Events (SSE)
- **URL**: `GET /stream/events`
- **Description**: Streams time updates and custom messages
- **Test**: `curl http://localhost:8000/stream/events`

### 3. File Streaming
- **URL**: `GET /stream/file/{filename}`
- **Description**: Streams specified file
- **Test**: `curl -O http://localhost:8000/stream/file/sample.txt`

### 4. JSON Streaming
- **URL**: `GET /stream/json`
- **Description**: Streams JSON array items one by one
- **Test**: `curl http://localhost:8000/stream/json`

### 5. Chat Simulation (SSE)
- **URL**: `GET /stream/chat`
- **Description**: Simulates a chat response stream
- **Test**: Open `http://localhost:8000/docs` and try the endpoint

## Interactive Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Testing

```bash
# Test text streaming
curl http://localhost:8000/stream/text

# Test SSE
curl http://localhost:8000/stream/events

# Test JSON streaming
curl http://localhost:8000/stream/json
```
