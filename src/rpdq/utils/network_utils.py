"""
Fonctions utilitaires réseau
"""

import socket

def is_port_open(host: str, port: int) -> bool:
    """Vérifie si un port TCP est ouvert"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        try:
            s.connect((host, port))
            return True
        except Exception:
            return False
