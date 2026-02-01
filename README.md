# Türkçe Duygu Analizi Projesi

Bu proje, Türkçe metinlerin duygu durumunu (pozitif/negatif) analiz eden bir makine öğrenmesi uygulamasıdır.

## Veri Seti
Kullanılan veri seti: [Turkish Sentiment Analysis Dataset (Kaggle)](https://www.kaggle.com/datasets/winvoker/turkishsentimentanalysisdataset)

## Hedef
Metin verilerini işleyerek, kullanıcı yorumlarının veya cümlelerin duygu durumunu tahmin eden bir model geliştirmek ve bunu bir web arayüzü ile sunmak.

## Kurulum

1. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

## Uygulamayı Başlatma

1. Terminalde şu komutu çalıştırın:
```bash
python -m uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

2. Tarayıcıda açın: http://localhost:8000

## Uygulamayı Durdurma

- Terminal penceresinde `Ctrl+C` tuşlarına basın.
