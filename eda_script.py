import pandas as pd
import os

data_path = 'data/train.csv'

if not os.path.exists(data_path):
    print(f"Hata: {data_path} bulunamadı!")
else:
    try:
        df = pd.read_csv(data_path)
        print("Dataset Bilgisi:")
        print(df.info())
        print("\nİlk 5 Satır:")
        print(df.head())
        print("\nSütun İsimleri:")
        print(df.columns)
        
        # Etiket dağılımına bak (Target column tahmin edilerek, genellikle 'label', 'target', 'sentiment' olur)
        # Sütun isimlerine göre hareket edeceğiz, şimdilik ilk tahmini yapalım
        possible_targets = ['label', 'target', 'sentiment', 'category', 'Rating']
        target_col = None
        for col in df.columns:
            if col.lower() in [t.lower() for t in possible_targets]:
                target_col = col
                break
        
        if target_col:
            print(f"\nHedef Değişken ('{target_col}') Dağılımı:")
            print(df[target_col].value_counts())
        else:
            print("\nHedef değişken adı otomatik bulunamadı, sütunları kontrol edin.")
            
    except Exception as e:
        print(f"Bir hata oluştu: {e}")
