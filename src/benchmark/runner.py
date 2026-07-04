"""Main benchmark runner entry point."""
import time
import torch


def benchmark(model, inputs):

    with torch.no_grad():

        start = time.perf_counter()

        outputs = model(**inputs)

        torch.cuda.synchronize() if torch.cuda.is_available() else None

        end = time.perf_counter()

    return end - start