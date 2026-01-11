import pandas as pd
import numpy as np
import pickle
import os
import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Configuration
DATA_PATH = '../data/news.csv'
MODEL_DIR = '../models'
MAX_WORDS = 10000
MAX_LEN = 100
EMBEDDING_DIM = 128
EPOCHS = 10  # Increased for better convergence on small data
BATCH_SIZE = 4

# Ensure model directory exists
if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

def load_and_preprocess():
    print("Loading data...")
    if not os.path.exists(DATA_PATH):
        print(f"Error: {DATA_PATH} not found.")
        return None, None, None

    df = pd.read_csv(DATA_PATH)
    
    # Text preprocessing
    print("Preprocessing text...")
    tokenizer = Tokenizer(num_words=MAX_WORDS, oov_token="<OOV>")
    tokenizer.fit_on_texts(df['text'])
    sequences = tokenizer.texts_to_sequences(df['text'])
    padded_sequences = pad_sequences(sequences, maxlen=MAX_LEN, padding='post', truncating='post')
    
    # Label encoding
    le = LabelEncoder()
    labels = le.fit_transform(df['label']) # FAKE -> 0, REAL -> 1 (usually F is before R, but check)
    # Check mapping
    print(f"Label Mapping: {dict(zip(le.classes_, le.transform(le.classes_)))}")

    return padded_sequences, labels, tokenizer, le

def build_model(vocab_size):
    print("Building model...")
    model = Sequential([
        Embedding(vocab_size, EMBEDDING_DIM, input_length=MAX_LEN),
        LSTM(64, return_sequences=False),
        Dropout(0.5),
        Dense(32, activation='relu'),
        Dense(1, activation='sigmoid')
    ])
    
    model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
    model.summary()
    return model

def main():
    X, y, tokenizer, le = load_and_preprocess()
    if X is None:
        return

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = build_model(len(tokenizer.word_index) + 1)
    
    print("Training model...")
    model.fit(X_train, y_train, epochs=EPOCHS, batch_size=BATCH_SIZE, validation_data=(X_test, y_test))
    
    print("Saving artifacts...")
    model.save(os.path.join(MODEL_DIR, 'truthnet_model.h5'))
    
    with open(os.path.join(MODEL_DIR, 'tokenizer.pickle'), 'wb') as handle:
        pickle.dump(tokenizer, handle, protocol=pickle.HIGHEST_PROTOCOL)
        
    with open(os.path.join(MODEL_DIR, 'label_encoder.pickle'), 'wb') as handle:
        pickle.dump(le, handle, protocol=pickle.HIGHEST_PROTOCOL)
        
    print("Model training completed and saved.")

if __name__ == "__main__":
    main()
