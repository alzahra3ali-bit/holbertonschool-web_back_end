#!/usr/bin/env python3
"""Module for serializing and deserializing custom objects with pickle."""

import pickle


class CustomObject:
    """Custom object with pickle serialization and deserialization."""

    def __init__(self, name, age, is_student):
        """Initialize name, age, and is_student attributes."""
        self.name = name
        self.age = age
        self.is_student = is_student

    def display(self):
        """Print the object attributes."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Is Student: {self.is_student}")

    def serialize(self, filename):
        """Serialize the current object instance to a file using pickle."""
        try:
            with open(filename, "wb") as f:
                pickle.dump(self, f)
            return None
        except Exception:
            return None

    @classmethod
    def deserialize(cls, filename):
        """Load and return a CustomObject instance from a pickle file."""
        try:
            with open(filename, "rb") as f:
                obj = pickle.load(f)
            if isinstance(obj, cls):
                return obj
            return None
        except Exception:
            return None
