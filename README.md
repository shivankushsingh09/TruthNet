# TruthNet - Fake News Detection Using NLP and Deep Learning

TruthNet is an advanced NLP-based application designed to identify fake news articles using Deep Learning. It utilizes a Bidirectional LSTM neural network to analyze linguistic patterns and determine the authenticity of a given text.

## Features
- **Deep Learning Model**: Built with TensorFlow/Keras using Bidirectional LSTM layers for captured textual context.
- **Premium Web Interface**: A modern, glassmorphism-inspired UI for easy news verification.
- **Real-time API**: Flask-based backend for serving predictions.
- **High Accuracy**: Trained on a large dataset of verified news articles.

## Tech Stack
- **Backend**: Python, Flask, TensorFlow, Scikit-learn
- **Frontend**: HTML5, Vanilla CSS, Javascript
- **Dataset**: Fake vs Real News Dataset

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Download Data & Preprocess
```bash
python src/download_data.py
python src/preprocess.py
```

### 3. Train the Model
```bash
python src/train.py
```

### 4. Run the Application
Start the backend from the root or src:
```bash
# From root
python src/app.py

# Or from src
cd src
python app.py
```
Then open `web/index.html` in your browser.

## Project Structure
```
TruthNet/
├── data/               # Raw and processed data (Handles multi-part CSVs)
├── models/             # Saved model files
├── src/
│   ├── preprocess.py   # Data cleaning, tokenization, and PART MERGING
│   ├── split_dataset.py# Utility to split large CSVs for GitHub
│   ├── train.py        # Model training logic
│   ├── inference.py    # Prediction logic
│   └── app.py          # Backend API server (Docker compatible)
├── web/
│   ├── index.html      # Frontend with Bootstrap 5
│   ├── styles.css      # Custom premium styles
│   └── script.js       # Frontend logic
└── requirements.txt
```

## Dataset Management (GitHub Support)
Since GitHub limits file sizes to 25MB, the 30MB dataset has been split into:
- `data/fake_real_news_part1.csv`
- `data/fake_real_news_part2.csv`

**Note**: The code (`src/preprocess.py`) will automatically detect and merge these parts if the master `fake_real_news.csv` is not present. This ensures a professional and seamless workflow for M.Tech/research projects.


## Docker Execution
TruthNet can be run easily using Docker:

1. **Build the Image**:
   ```bash
   docker build -t truthnet .
   ```

2. **Run the Container**:
   ```bash
   docker run -p 5000:5000 truthnet
   ```
Then visit `http://localhost:5000`.

## License
MIT License
