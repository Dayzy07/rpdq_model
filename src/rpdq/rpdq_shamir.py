"""
Implémentation du schéma de partage de secret de Shamir pour la fragmentation distribuée
"""

import random
from typing import List, Tuple

class ShamirSecretSharing:
    """Implémentation du schéma de Shamir (t,n)"""
    def __init__(self, prime: int = 2**127 - 1):
        self.prime = prime

    def split_secret(self, secret: int, threshold: int, num_shares: int) -> List[Tuple[int, int]]:
        """Divise un secret en n fragments avec seuil t"""
        if threshold > num_shares:
            raise ValueError("Le seuil ne peut pas dépasser le nombre de fragments")
        coefficients = [secret] + [random.randint(0, self.prime - 1) for _ in range(threshold - 1)]
        shares = []
        for x in range(1, num_shares + 1):
            y = sum(coef * pow(x, i, self.prime) for i, coef in enumerate(coefficients)) % self.prime
            shares.append((x, y))
        return shares

    def reconstruct_secret(self, shares: List[Tuple[int, int]]) -> int:
        """Reconstruit le secret à partir de t fragments minimum"""
        secret = 0
        for i, (xi, yi) in enumerate(shares):
            numerator = denominator = 1
            for j, (xj, _) in enumerate(shares):
                if i != j:
                    numerator = (numerator * (-xj)) % self.prime
                    denominator = (denominator * (xi - xj)) % self.prime
            lagrange_coef = (numerator * pow(denominator, -1, self.prime)) % self.prime
            secret = (secret + yi * lagrange_coef) % self.prime
        return secret
