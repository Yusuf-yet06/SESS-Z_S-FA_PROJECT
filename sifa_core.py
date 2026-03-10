import os
from ai_agents.guardian import SifaGuardian
from audio_engine.generator import SifaGenerator
from ai_agents.brain import SifaBrain

class SifaSistemi:
    def __init__(self):
        # Tüm birimler göreve hazır
        self.muhafiz = SifaGuardian()
        self.motor = SifaGenerator()
        self.brain = SifaBrain()

    def akilli_sifa_uretimi(self, kullanici_sikayeti):
        print(f"\n🧠 AI Şikayeti Analiz Ediyor: '{kullanici_sikayeti}'")
        
        # 1. AI ANALİZİ (Doğal dili anlar, Anayasa'dan başlık seçer)
        raw_hastalik = self.brain.analiz_et(kullanici_sikayeti)
        
        # AI'dan gelebilecek gereksiz karakterleri temizliyoruz (*, ", vb.)
        hastalik_adi = raw_hastalik.replace("*", "").replace('"', '').strip()
        print(f"🎯 AI Teşhisi: {hastalik_adi}")

        # 2. GÜVENLİK ANALİZİ (Muhafız Anayasa'ya ve limitlere bakar)
        rapor = self.muhafiz.frekans_analiz(hastalik_adi)
        
        if rapor["status"] == "error":
            print(f"❌ HATA: Muhafız onay vermedi! Sebep: {rapor['message']}")
            print("💡 İpucu: AI'nın seçtiği başlık Anayasa listesinde tam olarak yok.")
            return

        # 3. SES ÜRETİMİ (Motor frekansı dalgalara döker)
        print(f"🛡️ Güvenlik Onayı Alındı: {rapor['freq']} Hz")
        print(f"⚙️ Frekans motoru '{hastalik_adi}' için çalışıyor...")
        sinyal = self.motor.frekans_uret(rapor["freq"])
        
        # 4. İSİM TEMİZLEME VE KAYIT (Windows uyumlu hale getirme)
        temiz_isim = hastalik_adi.replace(" ", "_").replace("/", "-").replace("\\", "-")
        dosya_adi = f"Sifa_{temiz_isim}.wav"
        
        self.motor.dosyaya_kaydet(sinyal, dosya_adi)
        
        # 5. ÖZET RAPOR
        print("-" * 30)
        print(f"✅ İŞLEM BAŞARIYLA TAMAMLANDI!")
        print(f"📁 Dosya: {dosya_adi}")
        print(f"🎯 Hedef: {rapor['target']}")
        print(f"ℹ️ Açıklama: {rapor['desc']}")
        print("-" * 30)

# --- ANA ÇALIŞTIRMA BÖLÜMÜ ---
if __name__ == "__main__":
    merkez = SifaSistemi()
    
    # Buraya gerçek bir insan gibi şikayetini yazabilirsin
    # Örn: "Gardaşım dizlerim çok ağrıyor" veya "Uykusuzluk çekiyorum"
    sikayet = "Gardaşım midem yanıyor, sanki içinde ateş var."
    merkez.akilli_sifa_uretimi(sikayet)