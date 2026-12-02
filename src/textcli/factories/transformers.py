from typing import Callable, List

def create_replacer(old: str, new: str) -> Callable[[str], str]:
    """Возвращает функцию, заменяющую все вхождения old на new."""
    def transformer(text: str) -> str:
        return text.replace(old, new)
    transformer.__name__ = f"replace('{old}' -> '{new}')"
    return transformer

def create_prefix_adder(prefix: str) -> Callable[[str], str]:
    """Возвращает функцию, добавляющую префикс к каждой строке."""
    def transformer(text: str) -> str:
        return '\n'.join(prefix + line for line in text.split('\n'))
    transformer.__name__ = f"add_prefix('{prefix}')"
    return transformer

def create_word_filter(min_length: int) -> Callable[[str], str]:
    """Возвращает функцию, удаляющую все слова короче min_length."""
    def transformer(text: str) -> str:
        return ' '.join(
            word for word in text.split()
            if len(word) >= min_length
        )
    transformer.__name__ = f"filter_words(min_length={min_length})"
    return transformer

def create_pipeline(funcs: List[Callable]) -> Callable[[str], str]:
    """Возвращает функцию, применяющую список преобразователей слева направо."""
    funcs = list(funcs)
    def transformer(text: str) -> str:
        for func in funcs:
            text = func(text)
        return text
    transformer.__name__ = "pipeline(" + " -> ".join(f.__name__ for f in funcs) + ")"
    return transformer