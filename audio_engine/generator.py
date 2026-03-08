import numpy as np
import soundfile as sf
from data_law.frequencies import ANAYASA_DATA

class SifaGenerator:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate # Standart ses kalitesi

    def frekans_uret(self, hz, sure=5):
        """Saf Sinüs Dalgası Üretir (Deli Patron Modu)"""
        t = np.linspace(0, sure, int(self.sample_rate * sure), False)
        # 🛡️ 440 Hz standart nota yerine bizim şifalı Hz'imiz
        audio = np.sin(hz * 2 * np.pi * t)
        
        # Sesi yumuşat (Kulak tırmalamasın diye)
        audio *= 0.8
        return audio

    def dosyaya_kaydet(self, audio, dosya_adi="sifa_sinyali.wav"):
        """Üretilen şifayı fiziksel bir mühre (wav dosyasına) dönüştürür."""
        sf.write(dosya_adi, audio, self.sample_rate)
        print(f"✅ Şifa mühürlendi: {dosya_adi} dosyası hazır!")

# --- TEST ALANI ---
# --- TEST ALANI ---
if __name__ == "__main__":
    import os
    # Senin listendeki ilk isim PERIARTRIT olduğu için onu çağırıyoruz
    hastalik_adi = "PERIARTRIT" 
    
    # DİKKAT: Senin listende anahtar ismi "frekans" (freq değil)
    hz_degeri = ANAYASA_DATA[hastalik_adi]["frekans"]
    
    motor = SifaGenerator()
    sinyal = motor.frekans_uret(hz_degeri)
    
    # Kaydedilecek dosya adı
    ana_dizin = os.getcwd()
    dosya_yolu = os.path.join(ana_dizin, "test_periartrit_40hz.wav")
    
    motor.dosyaya_kaydet(sinyal, dosya_yolu)