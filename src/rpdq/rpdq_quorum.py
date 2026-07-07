"""
Module de gouvernance distribuée / quorum
"""

from typing import List

class QuorumManager:
    """Gestion du quorum pour les fragments et décisions distribuées"""
    def __init__(self, total_nodes: int, threshold: int):
        self.total_nodes = total_nodes
        self.threshold = threshold

    def has_quorum(self, votes: List[bool]) -> bool:
        """Vérifie si le quorum est atteint"""
        return votes.count(True) >= self.threshold
