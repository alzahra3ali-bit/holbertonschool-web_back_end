#!/usr/bin/env python3
"""Module for building a tuple from a string and a squared int or float."""

from typing import Tuple, Union


def to_kv(k: str, v: Union[int, float]) -> Tuple[str, float]:
    """Return a tuple containing k and the square of v."""
    return (k, float(v ** 2))
