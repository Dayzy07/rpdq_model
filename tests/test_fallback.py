import pytest
from rpdq.rpdq_fallback import FallbackManager

def dummy_success():
    return "ok"

def dummy_fail():
    raise Exception("Fail")

def test_fallback_success():
    fb = FallbackManager()
    result = fb.execute_with_fallback(dummy_success, dummy_fail, dummy_fail)
    assert result == "ok"
    assert fb.current_tier.name == "TIER1"

def test_fallback_tier2():
    fb = FallbackManager()
    result = fb.execute_with_fallback(dummy_fail, dummy_success, dummy_fail)
    assert result == "ok"
    assert fb.current_tier.name == "TIER2"

def test_fallback_tier3():
    fb = FallbackManager()
    result = fb.execute_with_fallback(dummy_fail, dummy_fail, dummy_success)
    assert result == "ok"
    assert fb.current_tier.name == "TIER3"

def test_fallback_all_fail():
    fb = FallbackManager()
    result = fb.execute_with_fallback(dummy_fail, dummy_fail, dummy_fail)
    assert result is None
