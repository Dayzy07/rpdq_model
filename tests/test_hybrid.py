import pytest
from rpdq.rpdq_multi_hybrid import MultiHybridManager, RPDQ_DEFAULT_CONFIG, HAS_OQS

pytestmark = pytest.mark.skipif(not HAS_OQS, reason="liboqs (oqs) non disponible")

def test_generate_keys():
    mgr = MultiHybridManager(RPDQ_DEFAULT_CONFIG['tier1'])
    keys = mgr.generate_keys()
    assert isinstance(keys, dict)
    for algo, pair in keys.items():
        assert len(pair) == 2
        pub, sec = pair
        assert isinstance(pub, bytes)
        assert isinstance(sec, bytes)

def test_encapsulate_multi():
    mgr = MultiHybridManager(RPDQ_DEFAULT_CONFIG['tier1'])
    keys = mgr.generate_keys()
    results = mgr.encapsulate_multi({k: v[0] for k, v in keys.items()})
    assert isinstance(results, dict)
    for algo, pair in results.items():
        ciphertext, shared_secret = pair
        assert isinstance(ciphertext, bytes)
        assert isinstance(shared_secret, bytes)
