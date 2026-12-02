from typing import List, Callable, Iterator

class Processor:
    """Применяет список преобразователей последовательно."""

    def __init__(self, transformers: List[Callable]):
        self._transformers = list(transformers)

    def process(self, text: str) -> str:
        """Применяет все преобразователи."""
        current = text
        for transformer in self._transformers:
            current = transformer(current)
        return current

    def __len__(self) -> int:
        return len(self._transformers)

    def __iter__(self) -> Iterator[Callable]:
        return iter(self._transformers)