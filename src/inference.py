import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import os
import sys

# Add the project root to sys.path to import preprocess
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.preprocess import clean_text

class TruthNetPredictor:
    def __init__(self, model_path=None, tokenizer_path=None):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if model_path is None:
            model_path = os.path.join(base_dir, 'models', 'truthnet_model.h5')
        if tokenizer_path is None:
            tokenizer_path = os.path.join(base_dir, 'models', 'tokenizer.pickle')
            
        print(f"Loading TruthNet Model from {model_path}...")
        self.model = tf.keras.models.load_model(model_path)
        with open(tokenizer_path, 'rb') as handle:
            self.tokenizer = pickle.load(handle)
        self.max_len = 300

    def predict(self, text):
        cleaned_text = clean_text(text)
        seq = self.tokenizer.texts_to_sequences([cleaned_text])
        padded = pad_sequences(seq, maxlen=self.max_len)
        
        prediction = self.model.predict(padded)[0][0]
        confidence = prediction if prediction > 0.5 else 1 - prediction
        label = "REAL" if prediction > 0.5 else "FAKE"
        
        return {
            "label": label,
            "confidence": float(confidence),
            "raw_score": float(prediction)
        }

if __name__ == "__main__":
    # This is for testing after training
    if os.path.exists('models/truthnet_model.h5'):
        predictor = TruthNetPredictor()
        sample_text = "Breaking: Scientists discover a new planet made entirely of chocolate."
        result = predictor.predict(sample_text)
        print(f"Result: {result}")
    else:
        print("Model file not found. Please train the model first.")
