"""
Security and privacy mode tests.
The model and TTS are mocked so no network downloads are needed.
"""
import os
import sys
import types
import pytest

# ── Mock heavy dependencies BEFORE importing app ──────────────────────────
# Mock model module
mock_model = types.ModuleType("model")
mock_model.generate_commentary = lambda text, max_new_tokens=30: "Amazing play right there!"
sys.modules["model"] = mock_model

# Mock tts_coqui module
mock_tts = types.ModuleType("tts_coqui")
mock_tts.synthesize_to_mp3 = lambda text: "/static/test.mp3"
sys.modules["tts_coqui"] = mock_tts

# Mock data_collection module
mock_dc = types.ModuleType("data_collection")
mock_dc.fetch_match_transcript = lambda url: "/tmp/match.json"
sys.modules["data_collection"] = mock_dc

# ── Now import the app ─────────────────────────────────────────────────────
os.environ.setdefault("API_KEY", "9e9f2f1c-3f6d-4b2e-8c6a-1d4f7e8b9c0a")
os.environ.setdefault("PRIVACY_MODE", "private")

from fastapi.testclient import TestClient
from app import app  # noqa: E402

client = TestClient(app, raise_server_exceptions=False)
API_KEY = os.environ["API_KEY"]


# ── Private mode tests ─────────────────────────────────────────────────────
class TestPrivateMode:
    def test_reject_missing_key(self):
        """Requests without x-api-key must be rejected with 401."""
        r = client.post("/comment", json={"text": "test"})
        assert r.status_code == 401
        assert r.json()["detail"] == "Invalid API key"

    def test_reject_wrong_key(self):
        """Requests with a wrong key must be rejected with 401."""
        r = client.post("/comment", json={"text": "test"}, headers={"x-api-key": "bad-key"})
        assert r.status_code == 401

    def test_accept_valid_key(self):
        """Requests with a correct key must succeed."""
        r = client.post("/comment", json={"text": "test"}, headers={"x-api-key": API_KEY})
        assert r.status_code == 200
        body = r.json()
        assert "commentary" in body
        assert "audio_url" in body


# ── Public mode tests ──────────────────────────────────────────────────────
class TestPublicMode:
    def setup_method(self, _):
        os.environ["PRIVACY_MODE"] = "public"
        # Reload the middleware setting in the running app
        import app as _app
        _app.PRIVACY_MODE = "public"

    def teardown_method(self, _):
        os.environ["PRIVACY_MODE"] = "private"
        import app as _app
        _app.PRIVACY_MODE = "private"

    def test_allow_without_key(self):
        """In public mode, requests without a key must succeed."""
        r = client.post("/comment", json={"text": "test"})
        assert r.status_code == 200

    def test_allow_with_key(self):
        """In public mode, requests with a valid key also succeed."""
        r = client.post("/comment", json={"text": "test"}, headers={"x-api-key": API_KEY})
        assert r.status_code == 200
