from .base import BaseAdapter

class SportsAdapter(BaseAdapter):
    def process_chunk(self, chunk_text: str) -> str:
        return f"Athletic sports commentary context: {chunk_text}"
