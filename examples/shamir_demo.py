"""
Exemple : Fragmentation Shamir (t,n)
Montre la création de fragments et reconstruction du secret.
"""

from rpdq.rpdq_shamir import ShamirSecretSharing

def main():
    secret = 123456789
    threshold = 3
    num_shares = 5
    
    print("=== Début Shamir Secret Sharing ===")
    shamir = ShamirSecretSharing()
    
    # Split
    shares = shamir.split_secret(secret, threshold, num_shares)
    print(f"Secret divisé en {num_shares} fragments (t={threshold}) :")
    for x, y in shares:
        print(f"({x}, {y})")
    
    # Reconstruction
    reconstructed = shamir.reconstruct_secret(shares[:threshold])
    print(f"Secret reconstruit à partir des {threshold} premiers fragments : {reconstructed}")
    assert reconstructed == secret, "Erreur de reconstruction !"
    
    print("Fragmentation et reconstruction réussies.")

if __name__ == "__main__":
    main()
