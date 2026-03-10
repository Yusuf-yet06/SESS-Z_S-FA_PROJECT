import os
from google import genai
from dotenv import load_dotenv
from data_law.frequencies import ANAYASA_DATA

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

class SifaBrain:
    def __init__(self):
        if not api_key:
            raise ValueError("❌ API Key bulunamadı! .env dosyasını kontrol et.")
        
        # Yeni nesil client yapılandırması
        self.client = genai.Client(api_key=api_key)
        # Model ismini tam stabil sürümüne çekiyoruz
        self.model_id = "gemini-1.5-flash" 

        self.context = f"""
        Sen 'Sessiz Şifa' projesinin zeki bir asistanısın. 
        Görevin: Kullanıcının şikayetini aşağıdaki listeden EN UYGUN başlıkla eşleştirmek.
        SADECE listedeki tam ismi cevap olarak dön, başka hiçbir şey yazma.
        
        LİSTE: {list(ANAYASA_DATA.keys())}
        """

    def analiz_et(self, kullanici_mesaji):
        komut = f"{self.context}\n\nKullanıcı Şikayeti: {kullanici_mesaji}"
        try:
            # generate_content yerine modelleri listeleyip en uygununu çağıran modern yapı
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=komut
            )
            # Eğer text boş gelirse veya hata dönerse kontrol et
            if response.text:
                return response.text.strip()
            else:
                return "HATA: AI boş cevap döndü."
        except Exception as e:
            return f"HATA: {str(e)}"