from .base import BaseAdapter

class MeetingAdapter(BaseAdapter):
    def process_chunk(self, chunk_text: str) -> str:
        return f"Corporate meeting summary context: {chunk_text}"
