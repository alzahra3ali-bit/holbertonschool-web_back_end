#!/usr/bin/env python3
"""Asynchronous generator module."""
import asyncio
import random
from typing import AsyncGenerator


async def async_generator() -> AsyncGenerator[float, None]:
    """Asynchronously wait 1 second 10 times and yield a random float in [0, 10)."""
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
