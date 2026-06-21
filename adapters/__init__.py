from .esports_adapter import EsportsAdapter
from .sports_adapter import SportsAdapter
from .news_adapter import NewsAdapter
from .meeting_adapter import MeetingAdapter

def get_adapter(source_type: str):
    """Factory function to return the correct adapter."""
    adapters = {
        "esports": EsportsAdapter,
        "sports": SportsAdapter,
        "news": NewsAdapter,
        "meeting": MeetingAdapter
    }
    # Default to esports if unknown
    adapter_class = adapters.get(source_type.lower(), EsportsAdapter)
    return adapter_class()
