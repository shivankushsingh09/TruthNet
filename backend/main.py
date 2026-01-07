from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.model import FakeNewsModel

app = FastAPI(title="TruthNet API", description="Fake News Detection Backend", version="1.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Model
model = FakeNewsModel()
# Attempt to load if exists
try:
    model.load()
except Exception as e:
    print(f"Warning: Could not load model: {e}")

class NewsRequest(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"message": "Welcome to TruthNet API. System is operational."}

@app.post("/predict")
def predict_news(request: NewsRequest):
    if not request.text:
       raise HTTPException(status_code=400, detail="Text is required")
    
    if not model.is_trained:
        return {"prediction": "Model not trained yet", "status": "warning"}

    prediction = model.predict(request.text)
    return {"prediction": prediction, "status": "success"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_trained": model.is_trained}

