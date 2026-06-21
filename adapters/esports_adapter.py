from .base import BaseAdapter

class EsportsAdapter(BaseAdapter):
    def process_chunk(self, chunk_text: str) -> str:
        return f"Esports play-by-play context: {chunk_text}"
