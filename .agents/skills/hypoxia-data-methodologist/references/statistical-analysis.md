# İstatistiksel analiz standardı

## İçindekiler

1. Analiz sözleşmesi
2. Betimsel analiz
3. Faz modelleri
4. Zaman dinamiği
5. Kontrast ve çoklu test
6. Tanılama ve duyarlılık
7. Raporlama

## 1. Analiz sözleşmesi

Modelden önce yaz:

- fizyolojik soru,
- popülasyon ve dahil edilen gruplar,
- bağımsız deney birimi,
- birincil ve ikincil sonuçlar,
- fazlar/zaman pencereleri,
- birincil karşılaştırmalar,
- kovaryatlar ve gerekçeleri,
- eksik veri/dışlama yaklaşımı,
- çoklu test ailesi,
- model tanılama ve duyarlılık planı.

Doğrulayıcı, destekleyici ve keşifsel analizleri ayır.

## 2. Betimsel analiz

- Grup/faz için gerçek sıçan n değerini göster.
- Ortalama±SD veya medyan/IQR seçimini dağılımla gerekçelendir.
- SEM'i bireysel değişkenlik özeti gibi kullanma.
- Grup özetinin yanında bireysel sıçan eğrilerini/noktalarını göster.
- Eksikliği grup×faz×değişken düzeyinde raporla.
- Başlangıç dağılımlarını “anlamlılık testiyle eşitlik kanıtı” olarak yorumlama.

## 3. Faz modelleri

Başlangıç modeli tasarım uygunsa:

`Value ~ Group * Phase + (1 | Subject)`

Şunları değerlendir:

- protokole göre akut ve kronik analizleri ayırma,
- sıçan içinde faz korelasyonu,
- rastgele eğim gereksinimi ve veri kapasitesi,
- heterojen artık varyansı,
- dönüşüm veya sağlam yöntem gereksinimi,
- eksik verinin rastgele olup olmadığı varsayımı.

Model karmaşıklaştıkça yakınsama ve aşırı uyumu denetle. Sadece yazılım çalıştırdı diye model uygun sayma.

## 4. Zaman dinamiği

Öncelikle fizyolojik olarak yorumlanabilir özetleri düşün:

- erken eğim,
- tepe/dip büyüklüğü,
- tepe zamanı,
- kararlılaşma/toparlanma süresi,
- geç dönem ortalaması,
- baseline'a göre AUC.

Bu ölçütlerde gürültü hassasiyeti ve pencere bağımlılığını simülasyon/duyarlılık ile incele.

Tüm seri modellenirse adaylar:

- parça doğrusal karma model,
- spline/GAMM,
- uygun korelasyon yapılı hiyerarşik model.

Yöntemi örneklem büyüklüğü, örnekleme sıklığı ve araştırma sorusuna göre seç. Binlerce satırı bağımsız gözlem kabul etme.

## 5. Kontrast ve çoklu test

- Omnibus etkileşimden sonra biyolojik olarak önceden belirlenmiş kontrastları kullan.
- Grup içi faz değişimi ile kontrol grubuna göre değişim farkını ayır.
- KET/SB/IST/IBU karşılaştırmalarını literatür ve protokol sorusuna göre önceliklendir.
- Aynı bilimsel ailede Holm gibi uygun düzeltme uygula.
- Çok sayıda `Feature_*` sonucunu birincil aileye sokma.
- Anlamsız sonucu “etki yok”, “eşdeğer” veya “gerekli değil” şeklinde sunma; eşdeğerlik için önceden tanımlı marj ve uygun tasarım gerekir.

## 6. Tanılama ve duyarlılık

- Artık dağılımı, heteroskedastisite ve etkili gözlemleri incele.
- Sıçan çıkarma/leave-one-subject duyarlılığını değerlendir.
- Faz penceresi alternatiflerini karşılaştır.
- Eksik veya QC bayraklı kayıtlarla/olmadan sonucu karşılaştır.
- Makul normalizasyon/dönüşüm kararlarını sınama.
- Sonucun yalnızca tek aykırı hayvana veya tek pencereye dayanıp dayanmadığını göster.

## 7. Raporlama

Her ana kontrast için:

- tahmin edilen değişim/fark,
- uygun birim,
- %95 güven aralığı,
- düzeltilmiş p-değeri,
- analizdeki sıçan sayısı,
- model ve referans kategorileri,
- fizyolojik yorum,
- iddia sınırı

ver.

“İstatistiksel olarak anlamlı” yerine mümkün olduğunda etki yönü ve büyüklüğüyle başla. Mekanizma verisi yoksa “uyumludur/düşündürür” dilini kullan.
