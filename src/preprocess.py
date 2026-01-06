import pandas as pd
import numpy as np
import re
import string
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.model_selection import train_test_split
import pickle
import os

# Get project root for absolute path handling
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def clean_text(text):
    text = text.lower()
    text = re.sub('\[.*?\]', '', text)
    text = re.sub('\\W', " ", text)
    text = re.sub('https?://\S+|www\.\S+', '', text)
    text = re.sub('<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', '', text)
    text = re.sub('\w*\d\w*', '', text)
    return text

def preprocess_data(file_path, max_features=10000, max_len=300):
    print("Loading data...")
    if not os.path.exists(file_path):
        print(f"{file_path} not found. Checking for parts...")
        part1 = file_path.replace('.csv', '_part1.csv')
        part2 = file_path.replace('.csv', '_part2.csv')
        if os.path.exists(part1) and os.path.exists(part2):
            print("Combining dataset parts...")
            df_part1 = pd.read_csv(part1)
            df_part2 = pd.read_csv(part2)
            df = pd.concat([df_part1, df_part2])
        else:
            raise FileNotFoundError(f"Could not find {file_path} or its parts.")
    else:
        df = pd.read_csv(file_path)
    
    # Simple label encoding: REAL -> 1, FAKE -> 0
    df['label'] = df['label'].apply(lambda x: 1 if x == 'REAL' else 0)
    
    print("Cleaning text...")
    df['text'] = df['text'].apply(clean_text)
    
    X = df['text'].values
    y = df['label'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Tokenizing...")
    tokenizer = Tokenizer(num_words=max_features)
    tokenizer.fit_on_texts(X_train)
    
    X_train_seq = tokenizer.texts_to_sequences(X_train)
    X_test_seq = tokenizer.texts_to_sequences(X_test)
    
    X_train_pad = pad_sequences(X_train_seq, maxlen=max_len)
    X_test_pad = pad_sequences(X_test_seq, maxlen=max_len)
    
    # Save tokenizer for inference
    models_dir = os.path.join(BASE_DIR, 'models')
    if not os.path.exists(models_dir):
        os.makedirs(models_dir)
        
    tokenizer_path = os.path.join(models_dir, 'tokenizer.pickle')
    with open(tokenizer_path, 'wb') as handle:
        pickle.dump(tokenizer, handle, protocol=pickle.HIGHEST_PROTOCOL)
        
    return X_train_pad, X_test_pad, y_train, y_test

if __name__ == "__main__":
    file_path = os.path.join(BASE_DIR, 'data', 'fake_real_news.csv')
    X_train, X_test, y_train, y_test = preprocess_data(file_path)
    print("Preprocessing complete.")
    print(f"Train set shape: {X_train.shape}")
    print(f"Test set shape: {X_test.shape}")
