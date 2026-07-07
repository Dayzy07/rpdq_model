"""
Fonctions pour calcul de métriques et statistiques
"""

import time

def measure_time(func, *args, **kwargs):
    """Mesure le temps d'exécution d'une fonction"""
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    return result, end - start
