import pandas as pd
import re
import string

def clean_text(text):
    """
    Metni temizler:
    - Küçük harfe çevirir.
    - Noktalama işaretlerini kaldırır.
    - Sayıları kaldırır.
    - Fazla boşlukları temizler.
    """
    if not isinstance(text, str):
        return ""
    
    # Küçük harfe çevir
    text = text.lower()
    
    # Noktalama işaretlerini kaldır (regex ile)
    # Türkçe karakterleri korumak önemli, bu yüzden [^\\w\\s] yerine string.punctuation kullanıyorum 
    # ama python'da string.punctuation sadece ASCII içerir. 
    # Daha güvenli olması için regex kullanalım.
    text = re.sub(r'[^\w\s]', '', text)
    
    # Sayıları kaldır
    text = re.sub(r'\d+', '', text)
    
    # Fazla boşlukları tek boşluğa indir
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def load_and_process_data(filepath):
    """
    Veriyi yükler, temizler ve dataframe döndürür.
    """
    try:
        # Encoding sorunu yaşanırsa farklı encodingler denenebilir
        # Önce yaygın olanlarını deneyelim
        try:
             df = pd.read_csv(filepath, encoding='utf-8')
        except UnicodeDecodeError:
             print("UTF-8 okuma hatası, cp1254 deneniyor...")
             df = pd.read_csv(filepath, encoding='cp1254') # Türkçe windows için yaygın

        print("Veri yüklendi. Temizleniyor...")
        df['cleaned_text'] = df['text'].apply(clean_text)
        
        # Label mapping (Opsiyonel ama iyi pratik)
        # Verimizde: Positive, Notr, Negative var
        label_mapping = {
            'Negative': 0,
            'Notr': 1,
            'Positive': 2
        }
        # Sadece bilinen label'ları alalım
        df = df[df['label'].isin(label_mapping.keys())]
        df['label_id'] = df['label'].map(label_mapping)
        
        print("Veri işleme tamamlandı.")
        return df
        
    except Exception as e:
        print(f"Veri yükleme hatası: {e}")
        return None

if __name__ == "__main__":
    # Test amaçlı
    df = load_and_process_data('../data/train.csv')
    if df is not None:
        print(df.head())
