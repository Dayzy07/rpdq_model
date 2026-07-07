from rpdq.rpdq_quorum import QuorumManager

def test_quorum_true():
    qm = QuorumManager(total_nodes=5, threshold=3)
    votes = [True, True, True, False, False]
    assert qm.has_quorum(votes)

def test_quorum_false():
    qm = QuorumManager(total_nodes=5, threshold=4)
    votes = [True, True, True, False, False]
    assert not qm.has_quorum(votes)
