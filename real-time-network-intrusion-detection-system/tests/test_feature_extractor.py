from src.feature_extractor import FlowTracker

def test_tracker_initialization():
    tracker = FlowTracker(timeout=5)
    assert tracker.timeout == 5
    assert tracker.flows == {}
