import customtkinter as ctk
from sifa_core import SifaSistemi
from data_law.frequencies import ANAYASA_DATA # Listeyi çekiyoruz

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SifaApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SESSİZ ŞİFA - Biyofrekans Kontrol Merkezi")
        self.geometry("850x600")

        self.sifa = SifaSistemi()
        self.hastalik_listesi = sorted(list(ANAYASA_DATA.keys())) # Alfabetik sırala

        # --- ARAYÜZ ELEMANLARI ---
        self.label_baslik = ctk.CTkLabel(self, text="🛡️ SESSİZ ŞİFA OPERASYON PANELİ", font=("Roboto", 26, "bold"))
        self.label_baslik.pack(pady=20)

        # 1. LİSTEDEN SEÇİM ALANI (Yeni Nesil Arama Kutusu)
        self.label_secim = ctk.CTkLabel(self, text="Şifa Kategorisini Seçin:", font=("Roboto", 14))
        self.label_secim.pack(pady=5)
        
        self.combobox_hastalik = ctk.CTkComboBox(self, values=self.hastalik_listesi, width=500, height=40)
        self.combobox_hastalik.pack(pady=10)
        self.combobox_hastalik.set("Bir kategori seçin veya yazın...") # Varsayılan yazı

        # 2. ÜRETİM BUTONU
        self.btn_uret = ctk.CTkButton(self, text="⚡ ŞİFAYI ÜRET VE MÜHÜRLE", command=self.manuel_islem_baslat, 
                                      fg_color="#1f6aa5", hover_color="#144870", font=("Roboto", 16, "bold"), height=50)
        self.btn_uret.pack(pady=25)

        # 3. BİLGİ EKRANI (LOG)
        self.textbox_log = ctk.CTkTextbox(self, width=700, height=250, font=("Consolas", 12))
        self.textbox_log.pack(pady=10)

    def manuel_islem_baslat(self):
        secilen = self.combobox_hastalik.get()
        
        if secilen == "Bir kategori seçin veya yazın..." or not secilen:
            self.log_yaz("⚠️ Lütfen geçerli bir kategori seçiniz!")
            return

        self.log_yaz(f"🚀 İşlem başlatıldı: {secilen}")
        
        try:
            # AI'yı bypass edip direkt Core'un üretim hattına giriyoruz
            # Bunun için sifa_core.py'deki üretim mantığını direkt çağırıyoruz
            rapor = self.sifa.muhafiz.frekans_analiz(secilen)
            
            if rapor["status"] == "error":
                self.log_yaz(f"❌ MUHAFIZ ENGELİ: {rapor['message']}")
                return

            sinyal = self.sifa.motor.frekans_uret(rapor["freq"])
            
            temiz_isim = secilen.replace(" ", "_").replace("/", "-").replace("\\", "-")
            dosya_adi = f"Sifa_{temiz_isim}.wav"
            self.sifa.motor.dosyaya_kaydet(sinyal, dosya_adi)

            self.log_yaz(f"✅ BAŞARI: {dosya_adi} dosyası mühürlendi.")
            self.log_yaz(f"ℹ️ Bilgi: {rapor['desc']}")
            self.log_yaz("-" * 50)
            
        except Exception as e:
            self.log_yaz(f"❌ SİSTEM HATASI: {str(e)}")

    def log_yaz(self, mesaj):
        self.textbox_log.insert("end", mesaj + "\n")
        self.textbox_log.see("end")

if __name__ == "__main__":
    app = SifaApp()
    app.mainloop()