from .base import BaseAdapter

class NewsAdapter(BaseAdapter):
    def process_chunk(self, chunk_text: str) -> str:
        return f"Breaking news context: {chunk_text}"
