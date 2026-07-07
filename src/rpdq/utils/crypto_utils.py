"""
Fonctions utilitaires cryptographiques
"""

import os
from hashlib import sha256

def generate_random_bytes(length: int) -> bytes:
    """Génère des octets aléatoires"""
    return os.urandom(length)

def hash_sha256(data: bytes) -> bytes:
    """Calcule le hash SHA-256 d'une donnée"""
    return sha256(data).digest()
