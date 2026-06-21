import os
import os
import uuid
from pathlib import Path
import wave
import contextlib

# Directory where static audio files are served
STATIC_DIR = Path(__file__).parent / 'static'
STATIC_DIR.mkdir(exist_ok=True)

def _create_dummy_wav(path: Path, duration_sec: float = 1.0):
    """Create a 1‑second silent WAV file for demo purposes."""
    framerate = 44100
    n_frames = int(framerate * duration_sec)
    with wave.open(str(path), 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16‑bit
        wf.setframerate(framerate)
        wf.writeframes(b'\x00\x00' * n_frames)

def synthesize_audio(text: str) -> str:
    """Return a URL to a dummy audio file.
    In a production version this would call a real TTS engine; for this free demo we
    generate a silent WAV file with a unique name and serve it via FastAPI static mount.
    """
    filename = f"{uuid.uuid4().hex}.wav"
    filepath = STATIC_DIR / filename
    # Create a tiny silent file – sufficient to prove the endpoint works.
    _create_dummy_wav(filepath)
    # Return the relative URL that FastAPI serves.
    return f"/static/{filename}"
