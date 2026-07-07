"""
Module de benchmarking RPDQ
"""

import time
from rpdq.utils.metrics import measure_time

def benchmark_function(func, iterations: int = 1000, *args, **kwargs):
    """Mesure le temps moyen d'exécution d'une fonction sur N itérations"""
    times = []
    for _ in range(iterations):
        _, elapsed = measure_time(func, *args, **kwargs)
        times.append(elapsed)
    avg_time = sum(times) / len(times)
    return avg_time
