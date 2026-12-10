# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Public analytics API."""

from .analytics import (
    benchmark_relative_metrics,
    calculate_metrics,
    periodic_return_tables,
    rolling_metrics,
)

__all__ = [
    "benchmark_relative_metrics",
    "calculate_metrics",
    "periodic_return_tables",
    "rolling_metrics",
]
