from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import joblib
import os
from src.preprocessing import clean_text

app = FastAPI(title="Türkçe Duygu Analizi API")

# Modelleri yükle
MODEL_PATH = os.path.join("models", "sentiment_model.pkl")
VECTORIZER_PATH = os.path.join("models", "tfidf_vectorizer.pkl")

model = None
vectorizer = None

def load_models():
    global model, vectorizer
    if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
        model = joblib.load(MODEL_PATH)
        vectorizer = joblib.load(VECTORIZER_PATH)
        print("Model ve vektörleştirici yüklendi.")
    else:
        print("UYARI: Model dosyaları bulunamadı! Lütfen önce model eğitimi yapın.")

# Uygulama başlarken yükle
load_models()

class SentimentRequest(BaseModel):
    text: str

class SentimentResponse(BaseModel):
    sentiment: str
    confidence: float # Opsiyonel, sklearn log_reg probability verebilir

@app.post("/predict", response_model=SentimentResponse)
async def predict_sentiment(request: SentimentRequest):
    if not model or not vectorizer:
        raise HTTPException(status_code=503, detail="Model henüz yüklenmedi.")
    
    cleaned_input = clean_text(request.text)
    
    # Vektörleştirme
    vec_input = vectorizer.transform([cleaned_input])
    
    # Tahmin
    prediction = model.predict(vec_input)[0]
    
    # Probability (Güven skoru) - Opsiyonel
    probs = model.predict_proba(vec_input)[0]
    confidence = max(probs)
    
    # Label mapping tersine çevir (preprocessing.py'daki ile aynı olmalı)
    label_map_inverse = {0: 'Negative', 1: 'Notr', 2: 'Positive'}
    sentiment_label = label_map_inverse.get(prediction, "Bilinmiyor")
    
    return SentimentResponse(sentiment=sentiment_label, confidence=confidence)

# Statik dosyaları sun (Frontend için)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
