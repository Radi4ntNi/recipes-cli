"""recipescli — обработка ингредиентов (Closure_3)."""
__version__ = "1.1.0"

from .analyzers import Analyzer
from .pipeline import Processor
from .logger import setup_logging

__all__ = ["Analyzer", "Processor", "setup_logging", "__version__"]
