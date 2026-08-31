# Proje bağlamı

## İçindekiler

1. Kuzey yıldızı
2. Bilimsel konum
3. Deneysel temel
4. Veri ve mevcut riskler
5. Analiz hiyerarşisi
6. Yol haritası
7. İddia sınırları

## 1. Kuzey yıldızı

Merkez soru:

> Elimdeki deneysel verileri fizyolojik olarak en doğru ve en verimli biçimde nasıl değerlendirebilirim; bu verilerden ürettiğim bilgi, gelecekte klinikte insana nasıl dokunabilir?

Çeviri zinciri:

**Hayvan WBP zaman serisi → solunum uyum dinamiği → erken öngörü sinyali/adayı → bağımsız insan doğrulaması → klinik kullanım → koşullar oluşursa ürün ve şirket**

Yayın ve tez zincirin sonu değil, bilimsel denetimden geçen ara çıktılardır.

## 2. Bilimsel konum

Proje gerçek hayvan deneyini sanala taşımayı değil, faz ortalamalarında kaybolabilecek zaman dinamiğini görünür kılmayı hedefler. Katma değer biyolojik protokol ile güvenilir istatistiksel/zamansal modelleme arasında çeviri katmanı kurmaktır.

Ana açıklayıcı soru:

> Kronik hipoksi sonrası gaz geçişlerinde ventilatuvar yanıt zaman içinde nasıl oluşur ve farmakolojik müdahaleler yanıtın büyüklüğünü, bileşenlerini ve dinamiğini nasıl değiştirir?

Ana kanal sorusu (31 Ağustos 2026'da taşıyıcı bulguya terfi etti):

> Bu etki hangi kanaldan geçiyor — ritim (`f`) mi, amplitüd (`TVb`) mi; ve ajanlar bu bakımdan birbirinden ayrışıyor mu?

Ana tahmin sorusu:

> Gaz geçişinden sonraki erken çok değişkenli solunum örüntüsü, görülmemiş bir sıçanın geç dönem kararlı MVb yanıtını tahmin edebilir mi?

## 3. Deneysel temel

- Tüm-vücut pletismografisi (WBP) ile sıçan solunum kayıtları kullanılır.
- Akut protokol kabaca normoksi → akut hipoksi → normoksi/toparlanma düzenindedir.
- Kronik protokol yedi günlük kronik hipoksi sonrası hipoksi/normoksi/yeniden hipoksi geçişlerini içerir.
- Repo grupları: `CON`, `DMSO`, `CSH_CON`, `CSH_DMSO`, `CSH_KET`, `CSH_SB`, `CSH_IST`, `CSH_IBU`.
- Grantin planladığı geniş tasarım ile repodaki yürütülmüş/analiz edilmiş alt çalışma aynı kabul edilmez.
- Uygulanan doz, zamanlama, faz süresi, gaz yüzdesi ve yayımlanmış veri çakışması danışmanla kesinleştirilmelidir.
- Danışmanın araştırma hattı kronik hipoksi, VAH/HVR, solunum nöral plastisitesi, serotonin/adenozin ve inflamasyon/glia eksenlerini kapsar.
- Repo yalnızca fizyoloji verisi içeriyorsa moleküler veya nöroinflamatuvar mekanizma doğrudan kanıtlanmış sayılmaz.
- Kanal ayrımı bu sınırı ihlal etmez: ayrışma **çıktı düzeyinde** raporlanır. "Frekans yolu etkilenmiştir" yazılabilir; "preBötC inhibe olmuştur" yazılamaz. Devre adları hipotez kurmak için kullanılır, sonuç beyan etmek için değil.

## 4. Veri ve mevcut riskler

- Kronik ham zaman serileri altı grup için sıçan düzeyinde solunum ve metabolizma sayfaları içerir.
- Kayıtlar çoğunlukla yaklaşık iki saniyelik örnekleme aralığına ve uzun kayıtlara sahiptir.
- Negatif zamanlar metin, pozitif zamanlar Excel seri zamanı olabilir.
- Mevcut zaman ayrıştırıcı pozitif/post-zero bölümünü düşürüyor olabilir; çözülmeden dinamik analiz veya LSTM yapılmaz.
- Ham dosyalarda çoğu kronik grup için 12 kayıt görünürken eski işlenmiş özetlerde bazı n değerleri düşüktür. `CSH_DMSO` ve IBU eksikliği uzlaştırılmalıdır.
- Faz sınırı, gazın kabine ulaşma gecikmesi, artefakt ve dışlama kuralları henüz kilitli değildir.
- Bağımsız deney birimi sıçandır; zaman penceresi veri çoğaltma yöntemi değil, aynı sıçan içindeki gözlem temsilidir.
- 🔴 **Temiz/kirli kanal (31 Ağustos 2026, kapandı):** kalibrasyon düzeltmesi yalnız `MVb` ve `TVb`'ye, yalnız bazı gruplara uygulanmıştır (`src/build_from_raw.py`); `f` ve `VCO2` hiç düzeltilmemiştir. Katsayılar cihaz kaydından değil türetilmiştir ve **kayıt bulunamayacaktır** (danışman beyanı). Sonuç: gruplar arası mutlak hacim karşılaştırması ana iddia olarak kullanılmaz; her sonuçta hangi kanala dayanıldığı yazılır; düzeltilmiş kanala dayanan birincil sonuçlar katsayısız hâliyle de verilir.

## 5. Analiz hiyerarşisi

1. Birincil sonuç: dakika ventilasyonu (`MVb`)
2. **Taşıyıcı bulgu — kanal ayrımı:** solunum frekansı (`f`) ve tidal hacim (`TVb`), her ajan için ayrı raporlanır. Destekleyici değil, ana bulgunun parçası.
3. Metabolik destek/kontrol: `VCO2`
4. Sınırlı dinamik ölçütler: erken eğim, tepe/dip, zaman-to-peak veya kararlılaşma, geç ortalama, AUC. Kazanç ile kinetik ayrı raporlanır.

Faz analizinde sıçan içi tekrarı koruyan karma model kullan. Önceden belirlenmiş kontrast, etki büyüklüğü, güven aralığı ve çoklu test düzeltmesi raporla.

PCA, KMeans ve türetilmiş fenotip özelliklerini ana fizyolojik kanıt olarak kullanma. Bağımsız biyolojik etiket olmadan kümeyi klinik fenotip sayma.

Model sırası: naif → doğrusal/ridge → uygun ağaç modeli → küçük LSTM. Tüm karşılaştırmaları sıçan düzeyinde aynı bölmelerde yap.

## 6. Yol haritası

0. Veri ve protokolü kilitle.
1. LSTM öncesi fizyolojik temeli kur; kongreyi ilk çıktı olarak hazırla.
2. Tezde erken veriden geç MVb tahminini basit modeller ve LSTM ile sınama.
3. Öngörü, fizyolojik güvenilirlik ve insan ölçülebilirliğini birlikte değerlendiren karar kapısından geç.
4. Bağımsız preklinik doğrulama yap.
5. İnsan karşılığını ve pilot protokolü tasarla.
6. Klinik/dış doğrulama ve gerçek dünya yararını göster.
7. Doğrulanmış ihtiyaç ve fayda varsa ürünleşme/şirketleşmeyi değerlendir.

LSTM:

- üstün ve güvenilir ise erken imzayı doğrulamaya taşı;
- basit model kadar iyi değilse basit modeli seç;
- hiçbir model güvenilir değilse negatif sonucu kabul edip hedef/veriyi sorgula;
- sinyal insanda ölçülemiyorsa klinik ürün iddiasını durdurup vekil ölçüm ara.

## 7. İddia sınırları

Mevcut hayvan verisiyle doğrudan:

- insanda etkinlik,
- klinik tanı veya tedavi,
- kişiselleştirilmiş oksijen dozu,
- yoğun bakım karar desteği,
- dijital ikiz,
- moleküler mekanizma,
- klinik ürün veya şirket değeri

iddia etme.

Savunulabilir katkı: hipoksik ventilatuvar uyumun zamansal/farmakolojik örüntüsünü göstermek, erken öngörü olasılığını dürüstçe sınamak ve insan doğrulamasına taşınabilecek açık hipotez üretmek.
