#!/usr/bin/env python3
"""Custom object serialization and deserialization using pickle."""

import pickle


class CustomObject:
    """Represent a custom object with pickle support."""

    def __init__(self, name, age, is_student):
        """Initialize CustomObject attributes."""
        self.name = name
        self.age = age
        self.is_student = is_student

    def display(self):
        """Print formatted object attributes."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Is Student: {self.is_student}")

    def serialize(self, filename):
        """Serialize this instance to a pickle file."""
        try:
            with open(filename, "wb") as f:
                pickle.dump(self, f)
        except Exception:
            return None

    @classmethod
    def deserialize(cls, filename):
        """Deserialize a CustomObject instance from a pickle file."""
        try:
            with open(filename, "rb") as f:
                obj = pickle.load(f)
            return obj if isinstance(obj, cls) else None
        except Exception:
            return None
