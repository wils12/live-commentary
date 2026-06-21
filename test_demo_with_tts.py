# test_demo_with_tts.py
import requests
import json
import time

BASE_URL = "http://127.0.0.1:8002"

def test_commentary():
    payload = {"text": "First blood!"}
    response = requests.post(f"{BASE_URL}/comment", json=payload)
    print("Status:", response.status_code)
    print(json.dumps(response.json(), indent=2))
    # Verify audio URL reachable
    audio_url = response.json().get("audio_url")
    if audio_url:
        audio_resp = requests.get(f"{BASE_URL}{audio_url}")
        print("Audio status:", audio_resp.status_code, "len", len(audio_resp.content))

if __name__ == "__main__":
    # Give server a moment to start if needed
    time.sleep(1)
    test_commentary()
