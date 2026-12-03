#!/usr/bin/env python3
"""Module for summing a list of floats."""

from typing import List


def sum_list(input_list: List[float]) -> float:
    """Return the sum of input_list as a float."""
    return float(sum(input_list))
