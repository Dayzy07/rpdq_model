"""
Exemple : Handshake TLS hybride avec RPDQ
Montre l'utilisation du module multi-hybridation pour un handshake simulé.
"""

from rpdq.rpdq_multi_hybrid import MultiHybridManager, RPDQ_DEFAULT_CONFIG

def main():
    print("=== Début Handshake RPDQ ===")
    
    # Initialisation multi-hybridation
    mh = MultiHybridManager(RPDQ_DEFAULT_CONFIG['tier1'] + 
                            RPDQ_DEFAULT_CONFIG['tier2'] + 
                            RPDQ_DEFAULT_CONFIG['tier3'])
    
    # Génération des clés
    keys = mh.generate_keys()
    print("Clés générées pour tous les algorithmes :")
    for algo, (pub, sec) in keys.items():
        print(f"- {algo}: public({len(pub)} bytes), secret({len(sec)} bytes)")
    
    # Encapsulation multi-algorithmes
    results = mh.encapsulate_multi({algo: pub for algo, (pub, _) in keys.items()})
    print("Encapsulation multi-algorithmes effectuée.")
    for algo, (ct, ss) in results.items():
        print(f"- {algo}: ciphertext({len(ct)} bytes), shared_secret({len(ss)} bytes)")

if __name__ == "__main__":
    main()
