import pytest
from rpdq.rpdq_shamir import ShamirSecretSharing

def test_split_and_reconstruct():
    shamir = ShamirSecretSharing()
    secret = 123456789
    shares = shamir.split_secret(secret, threshold=3, num_shares=5)
    assert len(shares) == 5

    # Reconstruction avec les 3 premiers fragments
    reconstructed = shamir.reconstruct_secret(shares[:3])
    assert reconstructed == secret

def test_threshold_error():
    shamir = ShamirSecretSharing()
    with pytest.raises(ValueError):
        shamir.split_secret(secret=42, threshold=6, num_shares=5)
