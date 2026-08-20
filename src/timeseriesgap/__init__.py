"""TimeSeriesGap: Detects gaps and outliers in time-series data and reports the windows."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]