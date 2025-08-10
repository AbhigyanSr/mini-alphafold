# tests/test_predictor.py
import pytest
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.inference.predictor import Predictor

def test_predictor_smoke_test():
    """A simple smoke test to ensure the predictor can be initialized."""
    try:
        _ = Predictor()
    except Exception as e:
        pytest.fail(f"Predictor initialization failed: {e}")