import os
from ai_agents.guardian import SifaGuardian
from audio_engine.generator import SifaGenerator

class SifaSistemi:
    def __init__(self):
        # Birimleri initialize ediyoruz (Zeka ve Kas)
        self.muhafiz = SifaGuardian()
        self.motor = SifaGenerator()

    def sifa_uretim_hatti(self, hastalik_adi):
        print(f"\n🔍 '{hastalik_adi}' için operasyon başlatıldı...")
        
        # 1. ANALİZ VE GÜVENLİK ONAYI (Ajan 1 Devrede)
        rapor = self.muhafiz.frekans_analiz(hastalik_adi)
        
        if rapor["status"] == "error":
            print(f"❌ HATA: {rapor['message']}")
            return

        print(f"🛡️ Muhafız Onayı: {rapor['freq']} Hz bulundu.")
        print(f"🛡️ Güvenlik Müdürü: Dinamik limit {rapor['limit']} Hz olarak mühürlendi.")
        
        # 2. ÜRETİM (Motor Devrede)
        print("⚙️ Ses motoru frekans dalgalarını işliyor...")
        sinyal = self.motor.frekans_uret(rapor["freq"])
        
        # 3. İSİM TEMİZLEME (Windows Engelini Aşma)
        # Dosya ismindeki yasaklı karakterleri ( / \ : * ? " < > | ) temizliyoruz
        temiz_isim = hastalik_adi.replace(" ", "_").replace("/", "-").replace("\\", "-")
        dosya_adi = f"Sifa_{temiz_isim}.wav"
        
        # 4. MÜHÜRLEME (Dosya Kayıt)
        # Masaüstündeki klasöre veya proje dizinine kayıt eder
        self.motor.dosyaya_kaydet(sinyal, dosya_adi)
        
        print(f"✅ BAŞARI: '{dosya_adi}' dosyası üretildi.")
        print(f"ℹ️ Bilgi: {rapor['desc']}")
        print(f"🎯 Hedef Bölge: {rapor['target']}")

# --- SİSTEMİ ATEŞLEME ---
if __name__ == "__main__":
    merkez = SifaSistemi()
    
    # TEST: Anayasa'daki ismi buraya tam yazıyoruz
    # Sen burayı istediğin hastalıkla değiştirebilirsin (Örn: "Parkinson")
    merkez.sifa_uretim_hatti("Alzheimer / Demans")