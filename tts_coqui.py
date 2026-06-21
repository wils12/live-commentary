# tts_gtts.py
import uuid
from pathlib import Path
from gtts import gTTS

STATIC_DIR = Path(__file__).parent / "static"
STATIC_DIR.mkdir(exist_ok=True)

def synthesize_to_mp3(text: str) -> str:
    """Generate an MP3 file for the given text using gTTS.
    Returns the URL path (/static/<uuid>.mp3)."""
    filename = f"{uuid.uuid4()}.mp3"
    output_path = STATIC_DIR / filename
    tts = gTTS(text=text, lang="en")
    tts.save(str(output_path))
    return f"/static/{filename}"
