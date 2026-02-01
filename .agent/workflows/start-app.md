---
description: Türkçe Duygu Analizi uygulamasını başlatma
---

# Uygulamayı Başlatma

## Ön Koşullar
Projenin bağımlılıkları yüklü olmalıdır. Eğer yüklü değilse:

```bash
cd C:\Users\BERK\.gemini\antigravity\scratch\data-science-project
pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

// turbo
1. Proje dizinine gidin ve FastAPI uygulamasını başlatın:

```bash
cd C:\Users\BERK\.gemini\antigravity\scratch\data-science-project
python -m uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

2. Tarayıcınızda açın: http://localhost:8000

## Uygulamayı Durdurma

Terminal penceresinde `Ctrl+C` tuşlarına basın veya şu komutu çalıştırın:

```bash
netstat -ano | findstr :8000
taskkill /PID <PID_NUMARASI> /F
```
