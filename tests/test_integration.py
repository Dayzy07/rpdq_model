import pytest
from rpdq.rpdq_multi_hybrid import MultiHybridManager, RPDQ_DEFAULT_CONFIG, HAS_OQS
from rpdq.rpdq_fallback import FallbackManager
from rpdq.rpdq_shamir import ShamirSecretSharing
from rpdq.rpdq_quorum import QuorumManager

@pytest.mark.skipif(not HAS_OQS, reason="liboqs (oqs) non disponible")
def test_full_flow():
    # 1. Multi-Hybrid keys
    hybrid_mgr = MultiHybridManager(RPDQ_DEFAULT_CONFIG['tier1'])
    keys = hybrid_mgr.generate_keys()

    # 2. Fallback simulation
    fb = FallbackManager()
    result = fb.execute_with_fallback(lambda: "ok", lambda: "fail", lambda: "fail")
    assert result == "ok"

    # 3. Shamir split/reconstruct
    shamir = ShamirSecretSharing()
    secret = 987654321
    shares = shamir.split_secret(secret, threshold=2, num_shares=3)
    reconstructed = shamir.reconstruct_secret(shares[:2])
    assert reconstructed == secret

    # 4. Quorum check
    quorum = QuorumManager(total_nodes=3, threshold=2)
    assert quorum.has_quorum([True, True, False])
    assert not quorum.has_quorum([True, False, False])

def test_fallback_shamir_quorum_flow():
    """Test d'intégration sans oqs: fallback + shamir + quorum"""
    # 1. Fallback
    fb = FallbackManager()
    result = fb.execute_with_fallback(lambda: "ok", lambda: "fail", lambda: "fail")
    assert result == "ok"

    # 2. Shamir
    shamir = ShamirSecretSharing()
    secret = 42
    shares = shamir.split_secret(secret, threshold=2, num_shares=4)
    assert len(shares) == 4
    reconstructed = shamir.reconstruct_secret(shares[:2])
    assert reconstructed == secret

    # 3. Quorum
    quorum = QuorumManager(total_nodes=4, threshold=3)
    assert quorum.has_quorum([True, True, True, False])
    assert not quorum.has_quorum([True, True, False, False])
