import sys
import os

# Add the parent directory (backend) to sys.path so we can import src modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.model import FakeNewsModel

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python src/train.py <path_to_dataset.csv>")
        # Create a dummy dataset for verification if none provided
        print("Creating dummy dataset for testing...")
        import pandas as pd
        dummy_data = pd.DataFrame({
            'text': [
                "The earth is flat and the moon is cheese.", 
                "NASA confirms earth is round.",
                "Aliens have landed in New York City.",
                "President signs new bill into law today."
            ],
            'label': ["FAKE", "REAL", "FAKE", "REAL"]
        })
        os.makedirs("data", exist_ok=True)
        dummy_path = "data/dummy_data.csv"
        dummy_data.to_csv(dummy_path, index=False)
        print(f"Dummy data saved to {dummy_path}")
        
        model = FakeNewsModel()
        model.train(dummy_path)
    else:
        data_path = sys.argv[1]
        model = FakeNewsModel()
        model.train(data_path)
