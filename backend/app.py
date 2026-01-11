from flask import Flask, render_template, request, jsonify
import tensorflow as tf
from tensorflow.keras.models import load_model, Sequential
from tensorflow.keras.layers import LSTM, Dense, Embedding, Dropout
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import numpy as np
import os

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')

MODEL_PATH = '../models/truthnet_model.h5'
TOKENIZER_PATH = '../models/tokenizer.pickle'
LABEL_ENCODER_PATH = '../models/label_encoder.pickle'

model = None
tokenizer = None
label_encoder = None

def load_artifacts():
    global model, tokenizer, label_encoder
    print("Loading model and artifacts...")
    try:
        # Load model
        if os.path. exists(MODEL_PATH):
             model = load_model(MODEL_PATH)
        else:
            print("Model not found. Please train the model first.")
            return

        # Load tokenizer
        if os.path.exists(TOKENIZER_PATH):
            with open(TOKENIZER_PATH, 'rb') as handle:
                tokenizer = pickle.load(handle)
        
        # Load label encoder
        if os.path.exists(LABEL_ENCODER_PATH):
            with open(LABEL_ENCODER_PATH, 'rb') as handle:
                label_encoder = pickle.load(handle)

        print("Artifacts loaded successfully.")
    except Exception as e:
        print(f"Error loading artifacts: {e}")

load_artifacts()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model or not tokenizer:
        return jsonify({'error': 'Model not loaded. Train the model first.'}), 500

    data = request.json
    text = data.get('text', '')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    # Preprocess
    sequences = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(sequences, maxlen=100, padding='post', truncating='post')

    # Predict
    prediction = model.predict(padded)[0][0]
    
    # Interpret
    # Assuming sigmoid output: 0 to 1. 
    # Check label encoder mapping in training. 
    # Usually we can infer or pass the label names. 
    # Let's say < 0.5 is Class 0, > 0.5 is Class 1.
    # In our training script: labels = le.fit_transform(df['label'])
    # We need to know which is which. 
    # We'll return the raw probability and let frontend interpret or interpret here.
    
    result_class = ""
    # We can use label_encoder if available, otherwise guess.
    if label_encoder:
        # prediction is probability of class 1
        predicted_idx = 1 if prediction > 0.5 else 0
        result_class = label_encoder.inverse_transform([predicted_idx])[0]
    else:
        # Fallback if LE not loaded
        result_class = "REAL" if prediction > 0.5 else "FAKE" # Assumption, might be flipped. 
        # Actually checking the training script: FAKE usually 0, REAL 1. 
    
    confidence = float(prediction) if prediction > 0.5 else float(1 - prediction)
    
    return jsonify({
        'prediction': result_class,
        'confidence': f"{confidence * 100:.2f}%", 
        'raw_score': float(prediction)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
