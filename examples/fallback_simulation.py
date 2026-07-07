"""
Exemple : Simulation du mécanisme de fallback automatique
Montre l'utilisation du module fallback avec injection de pannes.
"""

import random
import time
from rpdq.rpdq_fallback import FallbackManager

def primary_task():
    # Simule un échec aléatoire (~50% de chance)
    if random.random() < 0.5:
        raise Exception("Primary task failed")
    return "Primary Success"

def secondary_task():
    # Simule un échec aléatoire (~30% de chance)
    if random.random() < 0.3:
        raise Exception("Secondary task failed")
    return "Secondary Success"

def tertiary_task():
    # Tertiaire : toujours succès
    return "Tertiary Success"

def main():
    print("=== Simulation Fallback RPDQ ===")
    fm = FallbackManager()
    
    for i in range(10):
        print(f"\nEssai {i+1}")
        result = fm.execute_with_fallback(primary_task, secondary_task, tertiary_task)
        print(f"Résultat final : {result}")
        time.sleep(0.5)  # Pause pour lisibilité

if __name__ == "__main__":
    main()
