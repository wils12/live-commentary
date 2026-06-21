import pytest
from fastapi.testclient import TestClient
from app import app
from adapters import get_adapter
from adapters.esports_adapter import EsportsAdapter
from adapters.news_adapter import NewsAdapter
from adapters.sports_adapter import SportsAdapter
from adapters.meeting_adapter import MeetingAdapter
import cache

client = TestClient(app)

# Bypass security middleware for testing
@pytest.fixture(autouse=True)
def override_privacy_mode(monkeypatch):
    monkeypatch.setattr("app.PRIVACY_MODE", "public")

def test_adapter_factory():
    assert isinstance(get_adapter("esports"), EsportsAdapter)
    assert isinstance(get_adapter("news"), NewsAdapter)
    assert isinstance(get_adapter("sports"), SportsAdapter)
    assert isinstance(get_adapter("meeting"), MeetingAdapter)
    assert isinstance(get_adapter("unknown_xyz"), EsportsAdapter) # Default

def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "commentary_requests_total" in response.text

def test_commentary_with_source_and_caching(monkeypatch):
    # Mock generation to avoid real model calls
    monkeypatch.setattr("app.generate_commentary", lambda text: f"MOCKED: {text}")
    monkeypatch.setattr("app.synthesize_to_mp3", lambda text: "http://mock.audio/file.mp3")
    
    # Clear fallback cache
    cache._fallback_cache.clear()
    
    # First request
    req1 = {"text": "What a play!"}
    response1 = client.post("/comment?source=esports", json=req1)
    assert response1.status_code == 200
    res_json1 = response1.json()
    assert "MOCKED: Esports play-by-play context: What a play!" in res_json1["commentary"]
    
    # Second request (exact same text) should hit cache and not call mocked generate_commentary
    # We can test this by changing the mock and seeing if it returns the old cached value
    monkeypatch.setattr("app.generate_commentary", lambda text: "FAIL IF CALLED")
    response2 = client.post("/comment?source=esports", json=req1)
    assert response2.status_code == 200
    res_json2 = response2.json()
    assert res_json1["commentary"] == res_json2["commentary"]
    assert res_json1["audio_url"] == res_json2["audio_url"]
