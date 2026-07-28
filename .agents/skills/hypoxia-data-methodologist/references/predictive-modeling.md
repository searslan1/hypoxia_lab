# Tahmin ve LSTM standardı

## İçindekiler

1. Tahmin görevini kurma
2. Veri bölme ve sızıntı
3. Baseline ve model sırası
4. Değerlendirme
5. Açıklama ve sağlamlık
6. Sonuç yolları

## 1. Tahmin görevini kurma

Tahmin görevini tek cümlede tanımla:

> Gaz geçişinden sonraki ilk [X] dakikanın [kanalları], görülmemiş bir sıçanın [Y–Z] dakikalarındaki kararlı/geç `MVb` sonucunu tahmin edebilir mi?

`X`, `Y` ve `Z` değerlerini analiz sonucuna göre en iyi performans verecek biçimde seçme. Fizyoloji ve LSTM öncesi analizle gerekçelendir; birden çok pencere varsa önceden belirlenmiş duyarlılık olarak ele al.

Birincil hedefi sürekli değer olarak tut. Küme etiketini aynı özelliklerden üretip aynı veriden tahmin etmekten kaçın.

## 2. Veri bölme ve sızıntı

- Bölmeyi sıçan kimliği üzerinden yap.
- Aynı sıçanın hiçbir penceresini farklı fold/test bölümüne koyma.
- Ölçekleme, imputasyon, özellik seçimi, pencere seçimi ve hiperparametre ayarını yalnızca eğitim iç döngüsünde öğren.
- Örtüşen pencerelerin bağımlılığını koru.
- Test setini yalnızca bir kez nihai değerlendirmede kullan.
- Küçük n nedeniyle nested/grouped cross-validation veya uygun bootstrap belirsizliği değerlendir.
- Grup bilgisinin klinik kullanım anında bulunup bulunmadığını sorgula; bulunmayacaksa modele gizli kestirme yol olarak verme.

## 3. Baseline ve model sırası

Aynı bölmelerde:

1. Popülasyon/grup eğitim ortalaması
2. Son gözlemi sürdürme veya erken ortalama
3. Doğrusal/ridge
4. Uygun küçük ağaç tabanlı model
5. Küçük, düzenlileştirilmiş LSTM

Örneklem sayısı sıçan sayısıdır. Pencereler model eğitim gözlemini artırabilir ancak bağımsız n veya genellenebilirlik kanıtını artırmaz.

LSTM kapasitesini n değerine göre sınırlı tut; erken durdurma, dropout/weight decay gibi düzenlileştirmeyi yalnızca eğitim doğrulamasında seç.

## 4. Değerlendirme

Sürekli hedef için:

- MAE birincil aday,
- RMSE,
- bias,
- gözlenen–tahmin edilen grafiği,
- kalibrasyon eğimi/intercepti,
- hata dağılımı ve güven aralığı,
- grup ve başlangıç değeri alt kümelerinde performans

raporla.

Model karşılaştırmasını yalnızca ortalama skorla yapma; fold/subject düzeyi eşleştirilmiş hata farkı ve belirsizliği göster. Klinik olarak kabul edilebilir hata eşiği henüz yoksa bunu icat etme.

## 5. Açıklama ve sağlamlık

- Kanal/zaman ablasyonu ile hangi bilginin gerçekten gerekli olduğunu sınama.
- `f` ve `TVb` katkısının `MVb` öngörüsüyle fizyolojik tutarlılığını incele.
- SHAP gibi yöntemleri nedensel mekanizma olarak yorumlama.
- Zaman kaydırma, pencere uzunluğu, gürültü ve eksik kanal duyarlılığı yap.
- Modelin kötü çalıştığı sıçanları ve koşulları raporla.
- Tahmin belirsizliği yüksek olduğunda abstention/“karar verme” yaklaşımını gelecek klinik tasarım için düşün.

## 6. Sonuç yolları

- **LSTM güvenilir üstün:** Bağımsız preklinik doğrulama için aday sinyal ve pencereyi kilitle.
- **Basit model eşit/üstün:** Basit modeli seç; klinik çeviri değerini koru.
- **Hiçbiri güvenilir değil:** Negatif sonucu raporla; yeni etiket, daha iyi sinyal veya daha fazla bağımsız veri gereksinimini tanımla.
- **Tahmin var, insan karşılığı yok:** Klinik ürün iddiasını durdur; ölçülebilir vekil sinyal için köprü çalışması tasarla.

Performans sonucunu tek başına klinik yarar veya ürün-pazar uyumu olarak sunma.
