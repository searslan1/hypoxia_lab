# WBP veri denetimi

## İçindekiler

1. Veri soy ağacı
2. Excel ve zaman denetimi
3. Sıçan/sayfa eşleme
4. Kanal ve birim denetimi
5. Fazlandırma
6. Kalite kontrol
7. Uzlaştırma ve teslim

## 1. Veri soy ağacı

Her çıktı için şu zinciri kur:

**Orijinal Excel → çalışma sayfası → sıçan kimliği → ham zaman/kanal → dönüşüm → QC/dışlama → faz veya pencere → analiz tablosu → istatistik/model → şekil/iddia**

Zincirin bir halkası bilinmiyorsa bunu veri problemi olarak kaydet.

## 2. Excel ve zaman denetimi

- Dosyaları değiştirmeden önce dosya, sayfa, boyut ve sütun envanteri çıkar.
- Aynı sütundaki karma Excel türlerini incele.
- Negatif metin zamanlarını (`-HH:MM:SS`) ve pozitif Excel gün kesirlerini aynı saniye eksenine çevir.
- Pozitif zaman değerlerinin 24×60×60 ile saniyeye dönüştüğünü örnek hücrelerle doğrula.
- Sıfır çevresinde monotonluk, duplikasyon, geri sıçrama ve boşlukları raporla.
- Örnekleme aralığının medyanını, değişkenliğini ve uzun kesintileri hesapla.
- Ayrıştırma sonrası minimum/maksimum zaman ve satır sayısının ham dosyayla uyumunu test et.
- Ham hücreyi sessizce `NaN` yapma; ayrıştırılamayan değer sayısını ve örneklerini raporla.

## 3. Sıçan/sayfa eşleme

- Solunum ve metabolizma sayfalarını dosya sırasına kör güvenle eşleme.
- Sayfa adı, sıra, kayıt zamanı, gözlem uzunluğu ve varsa hayvan kimliği üzerinden eşleştir.
- Her grup için beklenen, bulunan, eşleşen, analiz edilen ve dışlanan n değerlerini ayrı tut.
- Aynı hayvanın iki kez sayılıp sayılmadığını kontrol et.
- Eski işlenmiş verideki n ile ham n farkını hayvan düzeyinde açıkla.

## 4. Kanal ve birim denetimi

Temel solunum kanalları: `f`, `TVb`, `MVb`, `Ti`, `Te`; destekleyici kanallar uygun olduğunda `PIFb`, `PEFb`, sıcaklık ve cihaz kalite kanallarıdır. Metabolik kanallar: `VO2`, `VCO2`, `RQ` ve gaz referans/çıkış değerleri.

- Birim ve vücut ağırlığı normalizasyonunu cihaz/protokol belgesinden doğrula.
- `MVb ≈ f × TVb` ilişkisinin birim ve tolerans içinde tutarlı olup olmadığını denetle.
- `RQ`, `Ti`, `Te`, frekans ve hacim için olanaksız sınırları literatür/protokol doğrulaması olmadan kesin dışlama eşiği sayma.
- Sıcaklık, nem ve akış değişimini ölçüm kalitesiyle ilişkilendir; fizyolojik etki olarak yorumlama.

## 5. Fazlandırma

- Faz isimlerini dosya adından veya sıfır işaretinden otomatik varsayma.
- Danışman/protokol faz sırasını, zaman işaretini ve mümkünse O2/CO2 gaz kanallarını birlikte kullan.
- Gazın oda/kabine ulaşma gecikmesini değerlendir.
- Baseline, geçiş, erken yanıt, tepe/dip, kararlı yanıt ve toparlanma pencerelerini fizyolojik gerekçeyle tanımla.
- Veri odaklı değişim noktası kullanılırsa protokol tabanlı sınırla karşılaştır ve keşifsel olarak işaretle.
- Farklı pencere tanımlarında duyarlılık analizi yap.

## 6. Kalite kontrol

Önceden yazılı kurallarla şu sorunları ara:

- uzun eksik/kesinti blokları,
- sabitlenmiş kanal,
- ani fizyolojik olmayan sıçramalar,
- hareket/plethysmography artefaktı,
- ventilasyon bileşenleri arasında tutarsızlık,
- sıcaklık veya akışla eşzamanlı sapma,
- metabolik ve solunum kaydı hizasızlığı.

Otomatik bayrak dışlama değildir. Bayrağı, grafiği ve nihai kararı dışlama günlüğünde ayır.

Her sıçan için en az:

- ham ve hafif görselleştirme amaçlı yumuşatılmış `MVb`,
- `f` ve `TVb`,
- faz/gaz işaretleri,
- eksik/artefakt işaretleri,
- kayıt uzunluğu

gösteren QC grafiği üret. Yumuşatılmış seriyi birincil analiz yerine koyma.

## 7. Uzlaştırma ve teslim

- Doğrulanmış ham seriden eski faz pencerelerini yeniden hesapla.
- Farkları sıçan bazında mutlak ve göreli olarak raporla.
- Farkı pencere, temizleme, yuvarlama, normalizasyon, dışlama veya dosya eksikliği ile sınıflandır.
- Açıklanamayan eski özeti doğrulayıcı analizde kullanma.

Teslim:

- makine-okunur envanter,
- veri sözlüğü,
- QC/dışlama günlüğü,
- sıçan QC grafikleri,
- eski-yeni uzlaştırma raporu,
- sürümlenmiş analiz veri seti,
- doğrulama testleri.
