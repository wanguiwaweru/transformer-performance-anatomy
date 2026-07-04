"""Sequence length experiment module."""
from src.models.loader import load_model
from src.benchmark.runner import benchmark

sequence_lengths = [
    128,
    256,
    512,
    1024,
]