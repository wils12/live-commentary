import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from model import generate_commentary
from tts_coqui import synthesize_to_mp3
from data_collection import fetch_match_transcript
from adapters import get_adapter
from cache import get_cached_commentary, set_cached_commentary
from monitoring import metrics_endpoint, COMMENTARY_REQUESTS, COMMENTARY_GENERATION_TIME, CACHE_HITS

app = FastAPI()
load_dotenv()
API_KEY = os.getenv("API_KEY")
PRIVACY_MODE = os.getenv("PRIVACY_MODE", "private")  # default private

class APIKeyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        import app as _self
        mode = getattr(_self, "PRIVACY_MODE", "private")
        if mode == "private" and request.headers.get("x-api-key") != _self.API_KEY:
            return JSONResponse(status_code=401, content={"detail": "Invalid API key"})
        return await call_next(request)

app.add_middleware(APIKeyMiddleware)

class Chunk(BaseModel):
    text: str
    # In a real system this would be the transcribed audio chunk

@app.post("/comment")
async def comment(chunk: Chunk, source: str = "esports"):
    COMMENTARY_REQUESTS.labels(source_type=source).inc()
    
    # 1. Check cache
    cached = get_cached_commentary(chunk.text)
    if cached:
        CACHE_HITS.inc()
        return cached

    # 2. Process via adapter
    adapter = get_adapter(source)
    processed_text = adapter.process_chunk(chunk.text)
    
    # 3. Generate commentary and audio
    with COMMENTARY_GENERATION_TIME.time():
        text_comment = generate_commentary(processed_text)
        audio_url = synthesize_to_mp3(text_comment)
        
    # 4. Cache the result
    set_cached_commentary(chunk.text, text_comment, audio_url)
    
    return {"commentary": text_comment, "audio_url": audio_url}

@app.get("/metrics")
async def metrics():
    return metrics_endpoint()

@app.get("/fetch_match")
async def fetch_match(url: str):
    """Fetch and cache a match transcript JSON, returning the local file path."""
    path = fetch_match_transcript(url)
    return {"transcript_path": path}

# Mount static directory for serving generated audio files
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    # Run with: uvicorn app:app --host 0.0.0.0 --port 8002
    uvicorn.run(app, host="0.0.0.0", port=8002)

import os
frontend_path = os.path.join(os.path.dirname(__file__), 'frontend', 'dist')
if os.path.exists(frontend_path):
    app.mount('/', StaticFiles(directory=frontend_path, html=True), name='frontend')
