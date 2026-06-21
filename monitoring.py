from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response

# Define metrics
COMMENTARY_REQUESTS = Counter(
    'commentary_requests_total',
    'Total number of commentary generation requests',
    ['source_type']
)

CACHE_HITS = Counter(
    'cache_hits_total',
    'Total number of cache hits for commentary generation'
)

COMMENTARY_GENERATION_TIME = Histogram(
    'commentary_generation_seconds',
    'Time spent generating commentary and audio'
)

def metrics_endpoint():
    """Returns the Prometheus metrics"""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
