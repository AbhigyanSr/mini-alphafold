# src/inference/predictor.py
import time

class Predictor:
    """A dummy predictor that simulates a model prediction."""
    def __init__(self):
        # In a real scenario, this is where you'd load a heavy model.
        # We'll simulate a long load time to test Streamlit's caching.
        print("Initializing the model... (this should only happen once)")
        time.sleep(3) # Simulate loading time
        self.labels = {0: "all_alpha", 1: "all_beta", 2: "alpha_beta"}
        print("Model initialized.")

    def predict(self, sequence: str) -> dict:
        """Simulates a prediction by returning a fixed output."""
        print(f"Predicting for sequence: {sequence[:10]}...")
        time.sleep(1) # Simulate prediction time
        
        # In a real model, you'd get a real prediction.
        # Here, we just return a sample result.
        result = {
            "sequence": sequence,
            "predicted_family": self.labels[len(sequence) % 3], # Simple logic for variety
            "confidence_score": 0.95
        }
        return result