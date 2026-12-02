import functools
import logging
from typing import Callable

logger = logging.getLogger(__name__)

def log_calls(func: Callable) -> Callable:
    """Декоратор, логирующий вызовы функции (до и после вызова)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Вызов '{func.__name__}' с аргументами {args}, {kwargs}")
        result = func(*args, **kwargs)
        logger.info(f"Результат: {result}")
        return result
    return wrapper

def count_calls(func: Callable) -> Callable:
    """Декоратор, считающий вызовы функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0 
    return wrapper

def retry(times: int = 3) -> Callable:
    """Декоратор с параметром для повторных попыток."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
            raise last_exception 
        return wrapper
    return decorator