from data_law.frequencies import ANAYASA_DATA

print("--- 🛡️ SESSİZ ŞİFA SİSTEM KONTROLÜ ---")

# 1. Veri Sayısı Testi
toplam = len(ANAYASA_DATA)
print(f"✅ Anayasa'da toplam {toplam} adet frekans tanımı bulundu.")

# 2. Örnek Veri Çekme Testi
# Not: Buradaki ismifrequencies.py'deki ile birebir aynı yazmalısın!
test_hastalik = "Alzheimer / Demans" 

if test_hastalik in ANAYASA_DATA:
    frekans = ANAYASA_DATA[test_hastalik]["freq"]
    hedef = ANAYASA_DATA[test_hastalik].get("target", "Belirtilmemiş")
    print(f"✅ {test_hastalik} verisi okundu: {frekans} Hz ({hedef})")
else:
    print(f"❌ HATA: '{test_hastalik}' ismi listede bulunamadı!")
    print("Mevcut isimlerden bazıları:", list(ANAYASA_DATA.keys())[:3])

print("-------------------------------------")