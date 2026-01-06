from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

# Define base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_DIR = os.path.join(BASE_DIR, 'web')

# Add project root to sys.path
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from src.inference import TruthNetPredictor

app = Flask(__name__, static_folder=WEB_DIR, static_url_path='')
CORS(app)

# Initialize predictor as None, load it on first request or specifically
predictor = None

def get_predictor():
    global predictor
    if predictor is None:
        model_path = os.path.join(BASE_DIR, 'models', 'truthnet_model.h5')
        if os.path.exists(model_path):
            predictor = TruthNetPredictor(
                model_path=model_path,
                tokenizer_path=os.path.join(BASE_DIR, 'models', 'tokenizer.pickle')
            )
        else:
            return None
    return predictor

@app.route('/', methods=['GET'])
def index():
    return send_from_directory(WEB_DIR, 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    if not data or 'text' not in data:
        return jsonify({"error": "No text provided"}), 400
    
    text = data['text']
    model_predictor = get_predictor()
    
    if model_predictor is None:
        return jsonify({"error": "Model not trained yet. Please train the model."}), 503
    
    try:
        result = model_predictor.predict(text)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/status', methods=['GET'])
def status():
    model_path = os.path.join(BASE_DIR, 'models', 'truthnet_model.h5')
    model_exists = os.path.exists(model_path)
    return jsonify({
        "status": "online",
        "model_trained": model_exists
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
