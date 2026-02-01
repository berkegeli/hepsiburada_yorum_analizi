import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import os
from preprocessing import load_and_process_data

# Yolları ayarla
DATA_PATH = os.path.join('data', 'train.csv')
MODEL_DIR = 'models'

def train_model():
    # 1. Veriyi Yükle ve İşle
    print("Veri yükleniyor ve işleniyor...")
    df = load_and_process_data(DATA_PATH)
    
    if df is None:
        print("Veri yüklenemedi, işlem durduruluyor.")
        return

    # 2. Veriyi Böl (Eğitim %80, Test %20)
    print("Veri bölünüyor...")
    X = df['cleaned_text']
    y = df['label_id']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # 3. Vektörleştirme (TF-IDF)
    print("Metinler vektörleştiriliyor (TF-IDF)...")
    # max_features=5000: En sık geçen 5000 kelimeyi al (Hız ve boyut için)
    tfidf = TfidfVectorizer(max_features=5000) 
    X_train_vec = tfidf.fit_transform(X_train)
    X_test_vec = tfidf.transform(X_test)
    
    # 4. Model Eğitimi (Logistic Regression)
    print("Model eğitiliyor...")
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train_vec, y_train)
    
    # 5. Değerlendirme
    print("Model değerlendiriliyor...")
    y_pred = model.predict(X_test_vec)
    print(f"Accuracy: {accuracy_score(y_test, y_pred)}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Negative', 'Notr', 'Positive']))
    
    # 6. Kaydetme
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
        
    print("Model ve vektörleştirici kaydediliyor...")
    joblib.dump(model, os.path.join(MODEL_DIR, 'sentiment_model.pkl'))
    joblib.dump(tfidf, os.path.join(MODEL_DIR, 'tfidf_vectorizer.pkl'))
    print("İşlem tamamlandı!")

if __name__ == "__main__":
    train_model()
