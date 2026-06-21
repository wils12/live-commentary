from abc import ABC, abstractmethod

class BaseAdapter(ABC):
    @abstractmethod
    def process_chunk(self, chunk_text: str) -> str:
        """
        Takes raw transcribed text and applies domain-specific
        processing or prompt-wrapping before passing to the AI model.
        """
        pass
