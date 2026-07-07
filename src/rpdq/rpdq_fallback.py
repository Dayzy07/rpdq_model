"""
Module de fallback automatique à trois niveaux
Assure la continuité de service en cas de défaillance
"""

import logging
from enum import Enum
from typing import Optional, Callable

class FallbackTier(Enum):
    """Niveaux de fallback"""
    TIER1 = 1
    TIER2 = 2
    TIER3 = 3

class FallbackManager:
    """Gestionnaire des mécanismes de fallback"""
    def __init__(self):
        self.current_tier = FallbackTier.TIER1
        self.failure_count = 0
        self.logger = logging.getLogger(__name__)

    def execute_with_fallback(self, primary_func: Callable, secondary_func: Callable, tertiary_func: Callable) -> Optional[any]:
        """Exécute une opération avec fallback automatique"""
        try:
            result = primary_func()
            self.logger.info("Opération réussie avec Tier 1")
            return result
        except Exception as e:
            self.logger.warning(f"Échec Tier 1: {e}, basculement vers Tier 2")
            self.failure_count += 1
            self.current_tier = FallbackTier.TIER2
        try:
            result = secondary_func()
            self.logger.info("Opération réussie avec Tier 2")
            return result
        except Exception as e2:
            self.logger.error(f"Échec Tier 2: {e2}, basculement vers Tier 3")
            self.current_tier = FallbackTier.TIER3
        try:
            result = tertiary_func()
            self.logger.info("Opération réussie avec Tier 3")
            return result
        except Exception as e3:
            self.logger.critical(f"Échec complet: {e3}")
            return None
