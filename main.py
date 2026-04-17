"""
FastAPI Streaming API Demo
Demonstrates various streaming capabilities in FastAPI.
"""

from fastapi import FastAPI, BackgroundTasks
from fastapi.responses import StreamingResponse, FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import AsyncGenerator
import asyncio
import json
import time
import os

app = FastAPI(
    title="FastAPI Streaming Demo",
    description="Demonstrates various streaming capabilities",
    version="1.0.0"
)

# Mount static files directory
app.mount("/static", StaticFiles(directory="."), name="static")

# Serve index.html at root
@app.get("/")
async def root():
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

# Ensure files directory exists
FILES_DIR = os.path.join(os.path.dirname(__file__), "files")
os.makedirs(FILES_DIR, exist_ok=True)

# Create sample files for demonstration
SAMPLE_FILE = os.path.join(FILES_DIR, "sample.txt")
if not os.path.exists(SAMPLE_FILE):
    with open(SAMPLE_FILE, "w", encoding="utf-8") as f:
        f.write("This is a sample text file for streaming demonstration.\n")
        f.write("Line 2: FastAPI can stream large files efficiently.\n")
        f.write("Line 3: Streaming is useful for large data responses.\n")
        f.write("Line 4: No need to load entire file into memory.\n")


# =============================================================================
# 1. Text Streaming - Stream text word by word
# =============================================================================
@app.get("/stream/text")
async def stream_text():
    """Stream a countdown from 10 to 1"""
    async def generate():
        for i in range(10, 0, -1):
            yield f"Countdown: {i}\n"
            await asyncio.sleep(0.5)
        yield "Done!"
    
    return StreamingResponse(generate(), media_type="text/plain")


# =============================================================================
# 2. Server-Sent Events (SSE) - Stream events to client
# =============================================================================
@app.get("/stream/events")
async def stream_events():
    """Stream Server-Sent Events with time updates"""
    async def event_generator():
        for i in range(10):
            # SSE format: data: <message>\n\n
            current_time = time.strftime("%H:%M:%S")
            yield f"event: time_update\ndata: {{'time': '{current_time}', 'count': {i}}}\n\n"
            await asyncio.sleep(1)
        
        # Send a final message
        yield f"event: close\ndata: Stream completed\n\n"
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"  # Disable nginx buffering
        }
    )


# =============================================================================
# 3. File Streaming - Stream large files efficiently
# =============================================================================
@app.get("/stream/file/{filename}")
async def stream_file(filename: str):
    """Stream a file without loading it entirely into memory"""
    file_path = os.path.join(FILES_DIR, filename)
    
    if not os.path.exists(file_path):
        # If file doesn't exist, create a dynamic file
        if filename == "large_file.txt":
            async def generate_large_file():
                for i in range(1000):
                    yield f"Line {i}: This is line {i} of a large file.\n"
            
            return StreamingResponse(
                generate_large_file(),
                media_type="text/plain",
                headers={"Content-Disposition": f"attachment; filename={filename}"}
            )
        return {"error": "File not found"}
    
    # Stream existing file
    return StreamingResponse(
        streaming_file_reader(file_path),
        media_type="text/plain",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )


async def streaming_file_reader(file_path: str, chunk_size: int = 1024):
    """Read file in chunks for streaming"""
    with open(file_path, "rb") as f:
        while chunk := f.read(chunk_size):
            yield chunk
            await asyncio.sleep(0)  # Yield control to event loop


# =============================================================================
# 4. JSON Streaming - Stream JSON array items
# =============================================================================
@app.get("/stream/json")
async def stream_json():
    """Stream JSON data as newline-delimited JSON (NDJSON)"""
    async def generate_json():
        data = [
            {"id": 1, "name": "Alice", "score": 95},
            {"id": 2, "name": "Bob", "score": 87},
            {"id": 3, "name": "Charlie", "score": 92},
            {"id": 4, "name": "Diana", "score": 88},
            {"id": 5, "name": "Eve", "score": 91},
        ]
        
        for item in data:
            yield json.dumps(item) + "\n"
            await asyncio.sleep(0.3)
    
    return StreamingResponse(
        generate_json(),
        media_type="application/x-ndjson"
    )


# =============================================================================
# 5. Chat-like Streaming (Simulating AI response)
# =============================================================================
@app.get("/stream/chat")
async def stream_chat(message: str = "Hello"):
    """Simulate a streaming chat response (like AI chat)"""
    async def generate_chat_response():
        # Simulated response that streams word by word
        full_response = (
            f"You said: '{message}'. "
            "Here's a streaming response that demonstrates "
            "how FastAPI can stream data in real-time. "
            "This is useful for AI chat applications, "
            "live notifications, and real-time updates. "
            "The response is being generated progressively!"
        )
        
        # Split into words and stream
        words = full_response.split(" ")
        for i, word in enumerate(words):
            yield f"data: {json.dumps({'word': word, 'index': i})}\n\n"
            await asyncio.sleep(0.1)
        
        # Send completion signal
        yield f"event: done\ndata: {json.dumps({'complete': True})}\n\n"
    
    return StreamingResponse(
        generate_chat_response(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )


# =============================================================================
# 6. Async Generator with Background Task
# =============================================================================
@app.get("/stream/progress")
async def stream_progress(background_tasks: BackgroundTasks):
    """Stream progress updates with background processing"""
    
    progress_data = {"progress": 0}
    
    async def update_progress():
        """Background task to update progress"""
        for i in range(1, 101):
            await asyncio.sleep(0.1)
            progress_data["progress"] = i
    
    async def generate_progress():
        while progress_data["progress"] < 100:
            yield f"data: {json.dumps({'progress': progress_data['progress']})}\n\n"
            await asyncio.sleep(0.2)
        
        yield f"data: {json.dumps({'progress': 100, 'status': 'complete'})}\n\n"
    
    background_tasks.add_task(update_progress)
    
    return StreamingResponse(
        generate_progress(),
        media_type="text/event-stream"
    )








