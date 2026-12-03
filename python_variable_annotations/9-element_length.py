#!/usr/bin/env python3
"""Module for computing lengths of elements in an iterable sequence."""

from typing import Iterable, List, Sequence, Tuple


def element_length(
    lst: Iterable[Sequence]
) -> List[Tuple[Sequence, int]]:
    """Return a list of tuples containing each sequence and its length."""
    return [(i, len(i)) for i in lst]
