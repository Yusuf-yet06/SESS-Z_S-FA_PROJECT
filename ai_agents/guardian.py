from data_law.frequencies import ANAYASA_DATA

class SifaGuardian:
    def __init__(self):
        self.min_safety_hz = 0.5
        self.max_safety_hz = 150.0  # Genel tıbbi üst sınır

    def frekans_analiz(self, hastalik_adi):
        """Labirentte arama yapar ve güvenlik mührü basar."""
        if hastalik_adi not in ANAYASA_DATA:
            return {"status": "error", "message": "Hastalık Anayasa'da bulunamadı!"}

        veri = ANAYASA_DATA[hastalik_adi]
        ana_freq = veri.get("freq") or veri.get("frekans") # İki yazımı da destekler

        # --- DİNAMİK LİMİT HESAPLAMA ---
        # Senin 30 dediğin yeri burada akıllandırıyoruz
        if ana_freq < 30:
            safety_limit = ana_freq + 5  # Düşük frekansta 5 Hz tolerans
        else:
            safety_limit = ana_freq * 1.10 # Yüksek frekansta %10 tolerans

        return {
            "status": "success",
            "freq": ana_freq,
            "limit": round(safety_limit, 2),
            "target": veri.get("target", "Genel"),
            "desc": veri.get("desc", "Açıklama yok.")
        }

# --- TEST BÖLÜMÜ ---
if __name__ == "__main__":
    guardian = SifaGuardian()
    sonuc = guardian.frekans_analiz("Alzheimer / Demans")
    print(f"🛡️ GÜVENLİK RAPORU:\n{sonuc}")