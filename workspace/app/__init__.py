"""
Application package exposing database helpers for student exercises.
"""

from .db import execute, fetch_all, fetch_one, iter_rows

__all__ = ["execute", "fetch_all", "fetch_one", "iter_rows"]

