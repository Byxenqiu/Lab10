"""textcli - пакет для обработки текстовых данных."""
__version__ = "1.0.0"

from .analyzers import Analyzer
from .pipeline import Processor

__all__ = ["Analyzer", "Processor", "__version__"]