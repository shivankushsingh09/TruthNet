import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd
from .preprocess import clean_text

class FakeNewsModel:
    def __init__(self, model_path=None):
        if model_path is None:
            # backend/src/../model/fake_news_model.pkl
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.model_path = os.path.join(base_dir, 'model', 'fake_news_model.pkl')
        else:
            self.model_path = model_path
            
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words='english', max_df=0.7)),
            ('clf', PassiveAggressiveClassifier(max_iter=50))
        ])
        self.is_trained = False

    def train(self, data_path: str):
        """
        Trains the model from a CSV file.
        Expects columns: 'text' and 'label' (REAL/FAKE or 1/0)
        """
        print(f"Loading data from {data_path}...")
        df = pd.read_csv(data_path)
        
        # Basic validation
        if 'text' not in df.columns or 'label' not in df.columns:
            raise ValueError("CSV must contain 'text' and 'label' columns")

        # Preprocess
        print("Preprocessing data...")
        df['text'] = df['text'].apply(clean_text)
        
        X = df['text']
        y = df['label']

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        print("Training model...")
        self.pipeline.fit(X_train, y_train)
        
        y_pred = self.pipeline.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        print(f"Model trained with accuracy: {acc:.4f}")
        
        self.is_trained = True
        self.save()
        return acc

    def predict(self, text: str):
        if not self.is_trained:
            self.load()
            
        cleaned_text = clean_text(text)
        prediction = self.pipeline.predict([cleaned_text])[0]
        # Get confidence/probability if supported (PassiveAggressive doesn't support predict_proba natively easily without calibration, 
        # but for simplicity we return just the label for now. 
        # We could use LogisticRegression if probability is needed)
        return prediction

    def save(self):
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        joblib.dump(self.pipeline, self.model_path)
        print(f"Model saved to {self.model_path}")

    def load(self):
        if os.path.exists(self.model_path):
            self.pipeline = joblib.load(self.model_path)
            self.is_trained = True
        else:
            print("No trained model found.")
