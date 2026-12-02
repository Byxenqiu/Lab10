from typing import Callable, List

class Analyzer:
    """Анализатор текста с историей применённых преобразователей."""

    def __init__(self, text: str):
        self._data = text
        self._history = []

    def __call__(self, transformer: Callable[[str], str]) -> 'Analyzer':
        """Применяет преобразователь, мутирует объект и пишет историю."""
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        preview = self._data[:50]
        if len(self._data) > 50:
            preview += "..."
        return f"Analyzer({preview!r}, history={self._history})"

    def history(self) -> List[str]:
        """Список имён применённых преобразователей."""
        return list(self._history)