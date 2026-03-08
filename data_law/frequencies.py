# 📜 SESSİZ ŞİFA - ANAYASA (EXTENDED)
ANAYASA_DATA = {  #
    "PERIARTRIT": {
        "frekans": 40, # Word'deki spesifik Hz değeri
        "mod": "Pulsed", # Veya senin belirttiğin akış tipi
        "sure": 20, # Dakika cinsinden seans süresi
        "not": "Eklem içi ödem ve hareket kısıtlılığı odaklı."
    },
    "PULMONER_REHAB": {
        "frekans": 25, # Akciğer kapasite artırıcı değer
        "mod": "Continuous",
        "sure": 15,
        "not": "Solunum kasları ve alveol aktivasyonu."
    },
    "Parkinson (Motor Kontrol)": {
        "freq": 40,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Bazal ganglionlardaki ritmik bozukluğu (Beta salınımını) kırarak titremeyi ve donmayı azaltır.",
        "safety_limit": 30, #%10 veya +5 Hz,  Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Alzheimer / Demans": {
        "freq": 40,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Mikroglia hücrelerini tetikleyerek beyindeki amiloid plaklarının temizlenmesine yardımcı olur.",
        "safety_limit": 30, #%10 veya +5 Hz, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Epilepsi (Nöbet Önleyici)": {
        "freq": 12 - 15 ,         # Word'deki Hz değeri
        "target": "SMR",   # Alpha, Beta, Gamma vb.
        "desc": "Kortikal uyarılabilirliği düşürerek nöbet eşiğini yükseltir (Koruyucu mod).",
        "safety_limit": 30, #%10 veya +5 Hz  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Multipl Skleroz (MS)": {
        "freq": 4-10,         # Word'deki Hz değeri
        "target": "Alpha/Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Sinir iletim hızını optimize eder ve MS kaynaklı yorgunluğu (fatigue) baskılar",
        "safety_limit": 30,
    },
    "Migren ve Küme Baş Ağrısı": {
        "freq": 0.5-4,         # Word'deki Hz değeri
        "target": "Low Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Trigeminal sinir üzerindeki aşırı uyarımı (overstimulation) baskılayarak ağrıyı söndürür.",
        "safety_limit": 30, # %10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "İnme (Felç) Rehabilitasyonu": {
        "freq": 10-20,         # Word'deki Hz değeri
        "target": "Beta",   # Alpha, Beta, Gamma vb.
        "desc": "Nöroplastisiteyi (beynin kendini onarmasını) tetikler, hasarlı bölge etrafındaki sinirleri aktif eder.",
        "safety_limit": 30, # %10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Otizm (Spektrum Destek)": {
        "freq": 8-12,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Amigdala üzerindeki aşırı duyarlılığı azaltarak 'Duyusal Aşırı Yüklenmeyi' (Meltdown) engeller.",
        "safety_limit": 30, #%10 veya +5 Hz,   # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Serebral Palsi (Spastisite)": {
        "freq": 60-100,         # Word'deki Hz değeri
        "target": "High Beta",   # Alpha, Beta, Gamma vb.
        "desc": "Kaslardaki aşırı tonusu (sertliği) spinal seviyede titreşimle gevşetir.",
        "safety_limit":  30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Afazi (Konuşma Bozukluğu)": {
        "freq": 6-15,         # Word'deki Hz değeri
        "target": "Alpha/SMR",   # Alpha, Beta, Gamma vb.
        "desc": "Broca alanını uyararak kelimelerin ritmik bir akışla (melodik terapi) telaffuzunu kolaylaştırır",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Nöropatik / Hayalet Ağrı": {
        "freq": 174,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Beyindeki ağrı haritasını manipüle ederek sinir uçlarındaki sahte sinyalleri baskılar.",
        "safety_limit":30, # %10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "DEHB (Odaklanma Sorunu)": {
        "freq": 15-22,         # Word'deki Hz değeri
        "target": "Beta",   # Alpha, Beta, Gamma vb.
        "desc": "Prefrontal korteksi uyararak dopamin salınımını ve dikkati optimize eder.",
        "safety_limit": 30, #%10 veya +5 Hz ,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Huzursuz Bacak Sendromu": {
        "freq": 0.5-2,         # Word'deki Hz değeri
        "target": "Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Sinir sistemi üzerindeki elektriksel yükü azaltarak bacaklardaki istemsiz dürtüleri sakinleştirir.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Akut Stres ve Panik Atak": {
        "freq": 0.5-2,         # Word'deki Hz değeri
        "target": "Epsilon/Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Amigdala aktivitesini anında yavaşlatarak 'Savaş ya da Kaç' tepkisini durdurur.",
        "safety_limit": 30, #%10 veya +5 Hz,# Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Genel Anksiyete (Kaygı": {
        "freq": 8-10,         # Word'deki Hz değeri
        "target": "Low Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Zihinsel geviş getirmeyi (rumination) keser ve parasempatik sistemi aktif eder.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Majör Depresyon": {
        "freq": 12-15,         # Word'deki Hz değeri
        "target": "SMR",   # Alpha, Beta, Gamma vb.
        "desc": "Sol prefrontal korteksi uyararak dopamin ve serotonin dengesini stabilize eder.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Sosyal Fobi ve Çekingenlik": {
        "freq": 7.83,         # Word'deki Hz değeri
        "target": "Schumann",   # Alpha, Beta, Gamma vb.
        "desc": "Hipotalamusu dengeleyerek bireyin Hipotalamusu dengeleyerek bireyin çevresiyle 'Topraklanma' ve güven bağını kurar.",
        "safety_limit":30, # %10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Öfke ve Agresyon Kontrolü": {
        "freq": 4-7,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Duygusal blokajları gevşetir, beynin limbik sistemindeki aşırı uyarımı baskılar.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Travma Sonrası Stres (TSSB)": {
        "freq": 2-5,         # Word'deki Hz değeri
        "target": "Delta/Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Travmatik anıların tetiklediği nöral fırtınaları yatıştırarak derin gevşeme sağlar",
    },        "safety_limit": 30, # %10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)

    "Zihinsel Yorgunluk (Burnout)": {
        "freq": 40,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Nöral senkronizasyonu artırarak zihinsel 'sis' tabakasını temizler ve odağı açar.",
        "safety_limit": 30, # %10 veya +5 Hz, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Obsesif Kompulsif Bozukluk": {
        "freq": 10-12,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Takıntılı düşünce döngülerini (loops) ritmik sürükleme ile kırarak zihni serbest bırakır.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "İnsomnia (Uykuya Dalamama)": {
        "freq": 4-6 ,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Beyni aktif Beta modundan alıp, uyku öncesi geçiş evresi olan Theta'ya sürükler.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Yüzeysel Uyku (Sık Uyanma)": {
        "freq": 0.5-3 ,         # Word'deki Hz değeri
        "target": "Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Dış uyaranlara karşı eşiği yükseltir, beyni en derin ve kesintisiz onarım fazına kilitler.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Narkolepsi (Gündüz Uykusu)": {
        "freq": 15-20 ,         # Word'deki Hz değeri
        "target": "Beta",   # Alpha, Beta, Gamma vb.
        "desc": "Gündüz saatlerinde uyanıklığı artırmak için beyni aktif frekansta tutar.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Gece Terörü / Kabus": {
        "freq": 2-4 ,         # Word'deki Hz değeri
        "target": "Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Bilinçaltı fırtınalarını yatıştırmak için beyni 'Güvenli Derinlik' seviyesinde sabitler.",
        "safety_limit": 30, # %10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    }, 
    "Sirkadiyen Ritim Bozukluğu": {
        "freq": 7.83,         # Word'deki Hz değeri
        "target": "Schumann",   # Alpha, Beta, Gamma vb.
        "desc": "Biyolojik saati doğal frekansla eşitleyerek jet-lag veya vardiyalı çalışma etkisini azaltır.",
        "safety_limit": 30, # %10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Sabah Sersemliği (Uyanma)": {
        "freq": 12-15,         # Word'deki Hz değeri
        "target": "SMR",   # Alpha, Beta, Gamma vb.
        "desc": "Alarmla beraber devreye girerek beyni kademeli olarak 'Standby' modundan aktif moda çıkarır",
        "safety_limit": 30, # %10 veya +5 Hz  ,# Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Uyku Apnesi (Destekleyici)": {
        "freq": 40,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Üst solunum yolu kas tonusunu mikroskobik titreşimlerle (vibroakustik) destekleyerek tıkanmayı azaltır.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Erken Latent Evre (Hazırlık)": {
        "freq": 8-12,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Anksiyete seviyesini düşürerek doğal oksitosin salınımını ve rahim ağzı gevşemesini destekler.",
        "safety_limit": 30, #%10 veya +5 Hz ,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Aktif Doğum (Şiddetli Sancı)": {
        "freq": 174 / 285 ,         # Word'deki Hz değeri
        "target": "Solfej",   # Alpha, Beta, Gamma vb.
        "desc": "Kapı Kontrol Teorisi ile beyindeki ağrı reseptörlerini meşgul eder, sancı sinyalini maskeler.",
        "safety_limit": 30, #%10 veya +5 Hz ,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Ikınma ve Final Aşaması": {
        "freq": 40,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Annenin odaklanmasını ve kas kontrolünü (motor becerilerini) en üst seviyeye çıkararak doğumu kolaylaştırır.",
        "safety_limit":30, # %10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Doğum Sonrası (Onarım)": {
        "freq": 528,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Doku iyileşmesini hızlandırır, anneyi sakinleştirir ve bebekle bağ kurma (bonding) frekansını aktif eder.",
        "safety_limit":30, # %10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Emzirme Dönemi (Süt Artışı)": {
        "freq": 6-8,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Prolaktin salınımını destekleyen derin gevşeme moduna sokarak süt verimliliğini artırır.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Postpartum (Doğum Sonrası Depresyon)": {
        "freq": 10,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Hormonal değişim kaynaklı duygusal dalgalanmaları dengeleyerek serotonin üretimini destekler.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Akut Kas Spazmı": {
        "freq": 40-60,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Kas iğciklerini titreştirerek (vibroakustik) sinir sistemine 'Gevşe' komutu gönderir ve kasılmayı çözer.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Laktik Asit Birikimi": {
        "freq": 80-100,         # Word'deki Hz değeri
        "target": "High Beta",   # Alpha, Beta, Gamma vb.
        "desc": "Lenfatik drenajı ve mikrosirkülasyonu hızlandırarak yorgunluk maddelerinin atılmasını sağlar.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Kronik Sırt ve Bel Ağrısı": {
        "freq": 174 ,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Beyindeki ağrı eşiğini (Pain Threshold) yükselterek kas kaynaklı sızıların algısını baskılar.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Eklem ve Bağ Dokusu Sertliği": {
        "freq": 285,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Hasarlı dokuların hücresel rezonansını düzenleyerek esnekliği ve hareket kabiliyetini artırır.",
        "safety_limit": 30, # %10 veya +5, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Genel Vücut Gerginliği": {
        "freq": 432,         # Word'deki Hz değeri
        "target": "Harmonik",   # Alpha, Beta, Gamma vb.
        "desc": "Otonom sinir sistemini dengeleyerek tüm kas gruplarında eş zamanlı gevşeme (Detant) sağlar.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Fibromiyalji (Hassasiyet)": {
        "freq": 0.5-2,         # Word'deki Hz değeri
        "target": "Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Merkezi sinir sistemindeki aşırı hassasiyeti (Sensitization) baskılayarak dokunma hassasiyetini azaltır.",
        "safety_limit":30, # %10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Taşikardi (Çarpıntı)": {
        "freq": 1-1.5,         # Word'deki Hz değeri
        "target": "Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Kalp hızını (BPM) ritmik sürükleme (entrainment) yöntemiyle aşağı çekerek ritmi stabilize eder.",
        "safety_limit":30, # %10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Hipertansiyon (Yüksek Tansiyon)": {
        "freq": 8-10,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Damar çeperlerindeki gerginliği azaltır (Vazodilatasyon) ve kan basıncını otonom olarak dengeler.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Düşük Enerji / Hipotansiyon": {
        "freq": 12-15,         # Word'deki Hz değeri
        "target": "SMR",   # Alpha, Beta, Gamma vb.
        "desc": "Sempatik sinir sistemini hafifçe uyararak kan dolaşımını canlandırır ve zindelik verir.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Hücresel Kan Akışı (Mikrosirkülasyon)": {
        "freq": 528,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Su moleküllerini rezonansa sokarak hücreler arası madde alışverişini ve oksijenlenmeyi hızlandırır.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Vagal Tonus (Kalp-Beyin Uyumu)": {
        "freq": 0.1,         # Word'deki Hz değeri
        "target": "VFL",   # Alpha, Beta, Gamma vb.
        "desc": "Kalp hızı değişkenliğini (HRV) optimize ederek kalp ile beyin arasındaki iletişimi senkronize eder.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Varis ve Ödem (Dolaşım Bozukluğu)": {
        "freq": 100-120,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Damar kapakçıklarının işlevini destekleyen mikroskobik titreşimlerle kanın geri dönüşünü kolaylaştırır.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Hiperventilasyon (Hızlı Nefes)": {
        "freq": 0.5-2,         # Word'deki Hz değeri
        "target": "Low Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Nefes merkezini yavaşlatarak sistemi 'Safe Mode'a çeker ve soluk alışverişini derinleştirir.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Astım ve Bronş Daralması": {
        "freq": 110-130,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Bronşlardaki düz kasları mikroskobik titreşimle (vibroakustik) gevşeterek hava yolunu açar.",
        "safety_limit":  30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Sığ Nefes (Oksijen Azlığı)": {
        "freq": 4-7,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Diyaframı ritmik vuruşlarla senkronize ederek nefesin ciğerlerin en altına (bazale) inmesini sağlar.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Öksürük ve Boğaz İrritasyonu": {
        "freq": 174,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Üst solunum yolundaki hassas sinir uçlarını sakinleştirerek öksürük refleksini baskılar.",
        "safety_limit":30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "KOAH (Destekleyici Terapi)": {
        "freq": 40,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Akciğer dokusundaki mukus hareketliliğini artırarak balgam atımını ve temizliği kolaylaştırır.",
        "safety_limit":30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Nefes Darlığı (Anksiyete Kaynaklı)": {
        "freq": 10,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Göğüs kafesi kaslarındaki gerginliği çözerek 'boğulma' hissini ortadan kaldırır.",
        "safety_limit":30, # %10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Psikosomatik Ağrılar": {
        "freq": 174,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Beyindeki ağrı merkezini (Thalamus) sakinleştirerek, zihnin ürettiği 'hayalet' sızıları söndürür.",
        "safety_limit":30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Fibromiyalji": {
        "freq": 0.5-2,         # Word'deki Hz değeri
        "target": "Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Merkezi sinir sistemindeki aşırı duyarlılığı baskılayarak, dokunma ve baskı ağrısını normalize eder.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Duygusal Travma Ağrısı": {
        "freq": 285,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Hücresel hafızadaki stres yükünü boşaltarak, bedene yansıyan (boyun, sırt vb.) kronik gerginliği çözer.",
        "safety_limit":30, # %10 veya +5 Hz ,# Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Ağrı Döngüsü (Loop)": {
        "freq": 10,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Beynin sürekli ağrıya odaklanma modunu kırar, dikkati başka yöne (nöral plastik akış) kaydırır.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Somatizasyon (Mide/Karın)": {
        "freq": 4-7,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Bağırsak-beyin aksındaki gerilimi düşürerek psikolojik kaynaklı spazm ve ağrıları dindirir.",
        "safety_limit":30, # %10 veya +5 Hz, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Gerilim Tipi Baş Ağrısı": {
        "freq": 1-3,         # Word'deki Hz değeri
        "target": "Low Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Şakak ve ense kaslarındaki elektriksel fırtınayı dindirerek 'mengene' hissini ortadan kaldırır.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Migren (Ata kAnı)": {
        "freq": 0.5-1.5,         # Word'deki Hz değeri
        "target": "Low Delta",   # Alpha, Beta, Gamma vb.
        "desc": "Trigeminal sinirdeki aşırı elektriksel deşarjı baskılar ve beyin damarlarındaki zonklamayı dindirir.",
        "safety_limit": 30, #%10 veya +5 Hz, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Gerilim Tipi Baş Ağrısı": {
        "freq": 10,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Kafa derisi ve boyun kaslarındaki mikro-kasılmaları gevşeterek 'mengene' hissini ortadan kaldırır.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Küme (Cluster) Baş Ağrısı": {
        "freq": 174,         # Word'deki Hz değeri
        "target": "Onarıcı",   # Alpha, Beta, Gamma vb.
        "desc": "Göz arkasındaki yoğun sinirsel baskıyı nöral frekans maskeleme ile bloke eder.",
        "safety_limit": 30, #%10 veya +5 Hz, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Sinüzit Kaynaklı Ağrı": {
        "freq": 120-140,         # Word'deki Hz değeri
        "target": "Gamma",   # Alpha, Beta, Gamma vb.
        "desc": "Sinüs boşluklarındaki mukusu titreşimle (vibroakustik) hareketlendirir ve basıncı düşürür.",
        "safety_limit": 30, #%10 veya +5 Hz,  # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Göz Yorgunluğu / Ekran Ağrısı": {
        "freq": 4-6,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Optik sinirler üzerindeki gerilimi düşürerek beyni 'Görsel Dinlenme' moduna sokar.",
        "safety_limit": 30, #%10 veya +5 Hz , # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Aura (Migren Öncesi)": {
        "freq": 7.83,         # Word'deki Hz değeri
        "target": "Schumann",   # Alpha, Beta, Gamma vb.
        "desc": "Beyindeki elektriksel dalgalanmayı (SDC) stabilize ederek atağın şiddetlenmesini engeller.",
        "safety_limit": 30, #%10 veya +5 Hz ,# Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Öğrenme ve Süper Hafıza": {
        "freq": 10-12,         # Word'deki Hz değeri
        "target": "Alpha",   # Alpha, Beta, Gamma vb.
        "desc": "Beyni 'Süper Öğrenme' moduna sokar. Bilginin kalıcı hafızaya işlenmesini (Long-term Potentiation) kolaylaştırır.",
        "safety_limit": 30, #%10 veya +5 Hz, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Öğrenme ve Süper Hafıza": {
        "freq": 4.5-6.5,         # Word'deki Hz değeri
        "target": "Theta",   # Alpha, Beta, Gamma vb.
        "desc": "Dopamin döngüsünü stabilize ederek, yoksunluk krizlerindeki (sigara, şeker vb.) zihinsel baskıyı frekansla gevşetir.",
        "safety_limit": 30, # %10 veya +5, # Hz değerinin biraz üstü (Emniyet kilidi)
    },
    "Epilepsi/Kalp Pili Engeli": {
        "AI oto onayı": "hayır",
        "sebebi": "Anlık olarak veya sonradan gelecek nöbetlere önlemek içindir.", 
    },
    "Seans Süresi": {
        "AI oto onayı": "Evet",        
        "sebebi": "Akademik veri setine (Tezlere) göre AI belirleyecek.",
    },
    "Anlık Hz Değişimi": {
       "AI oto onayı": "Evet",
       "Sebebi":"Kullanıcının nabzına/tepkisine göre AI karar verecek.",
    },
    "Ses Şiddeti (dB)": {
    "AI oto onayı": "Evet",
    "Sebebi":"AI, ortamdaki gürültüyü mikrofonla ölçüp sesi ona göre optimize edecek.",
    },
}
# 📜 ANAYASA SORGULAMA MOTORU
def validate_frequency(disease_name, requested_hz):
    """Uzmanların (Pirlerin) en sevdiği kısım: Güvenlik Kontrolü!"""
    data = ANAYASA_DATA.get(disease_name.upper())
    if data:
        # Eğer istenen Hz, güvenlik sınırını aşarsa sistemi durdur!
        if requested_hz > data["safety_limit"]:
            return False, f"⚠️ GÜVENLİK İHLALİ: {disease_name} için max {data['safety_limit']} Hz sınırı aşıldı!"
        return True, "✅ Frekans güvenli, mühür basılabilir."
    return False, "❌ Hastalık tanımı bulunamadı!"