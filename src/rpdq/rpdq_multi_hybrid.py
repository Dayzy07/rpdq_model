"""
Module de multi-hybridation algorithmique RPDQ
Gère la combinaison simultanée de 3+ algorithmes PQC
"""

try:
    import oqs
    HAS_OQS = True
except ImportError:
    oqs = None
    HAS_OQS = False

from typing import List, Dict, Tuple
import logging

class MultiHybridManager:
    """Gestionnaire de la multi-hybridation algorithmique"""
    def __init__(self, algorithms: List[str]):
        self.algorithms = algorithms
        self.key_pairs = {}
        self.logger = logging.getLogger(__name__)

    def generate_keys(self) -> Dict[str, Tuple[bytes, bytes]]:
        """Génère les paires de clés pour tous les algorithmes"""
        if not HAS_OQS:
            raise ImportError(
                "Le module 'oqs' (liboqs) est requis pour la génération de clés PQC. "
                "Installez-le avec: pip install oqs"
            )
        for algo in self.algorithms:
            with oqs.KeyEncapsulation(algo) as kem:
                public_key = kem.generate_keypair()
                secret_key = kem.export_secret_key()
                self.key_pairs[algo] = (public_key, secret_key)
        return self.key_pairs

    def encapsulate_multi(self, public_keys: Dict[str, bytes]) -> Dict[str, Tuple[bytes, bytes]]:
        """Encapsulation multi-algorithmes"""
        if not HAS_OQS:
            raise ImportError(
                "Le module 'oqs' (liboqs) est requis pour l'encapsulation PQC. "
                "Installez-le avec: pip install oqs"
            )
        results = {}
        for algo, pub_key in public_keys.items():
            with oqs.KeyEncapsulation(algo) as kem:
                ciphertext, shared_secret = kem.encap_secret(pub_key)
                results[algo] = (ciphertext, shared_secret)
        return results

# Configuration par défaut RPDQ
RPDQ_DEFAULT_CONFIG = {
    'tier1': ['Kyber768', 'Dilithium3'],
    'tier2': ['SPHINCS+-SHA256-128f'],
    'tier3': ['Classic-McEliece-348864']
}
