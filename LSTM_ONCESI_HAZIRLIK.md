# LSTM Öncesi Bilimsel ve Veri Hazırlığı

Bu aşama yalnızca kongre hazırlığı değildir. Kongre bildirisi ile tezdeki LSTM çalışmasının ortak bilimsel ve teknik temelidir. Çalışma [VIZYON.md](VIZYON.md) ve [YOL_HARITASI.md](YOL_HARITASI.md) çerçevesinde yürütülür.

## Danışman görüşmesinden korunan temel

Danışman görüşmesindeki biyolojik omurga değiştirilmez:

- Gerçek bir kronik/akut hipoksi protokolü vardır.
- Aynı sıçan farklı gaz fazlarında tekrar ölçülmüştür.
- Temel fizyolojik çıktı toplam/dakika ventilasyonudur (`MVb`).
- Solunum frekansı (`f`) ve tidal hacim (`TVb`), MVb değişiminin nasıl oluştuğunu açıklar.
- `VCO2`, ventilasyondaki değişimin metabolik taleple açıklanıp açıklanamayacağını değerlendirmek için kullanılır.
- İlaç grupları, hipoksiye ventilatuvar uyumun farmakolojik olarak nasıl değiştiğini sorgular.
- Faz ortalamaları biyolojik anlatının başlangıcıdır; zaman serisi bu ortalamalarda kaybolan geçiş dinamiğini açığa çıkarır.

Görüşmedeki biyolojik protokol korunurken, istatistiksel yöntem bağımsız olarak doğrulanır. Aynı sıçanın fazları bağımsız gözlem gibi ele alınmaz; SD/SEM ayrımı ve çoklu karşılaştırmalar doğru uygulanır.

## Kilitlenecek ana fizyolojik soru

### Açıklayıcı soru

Kronik hipoksi sonrası gaz geçişlerinde ventilatuvar yanıt zaman içinde nasıl oluşur ve farmakolojik müdahaleler bu yanıtın büyüklüğünü, bileşenlerini ve dinamiğini nasıl değiştirir?

**Kanal alt sorusu (31 Ağustos 2026'da taşıyıcı bulguya terfi etti):** Bu değişim ritim kanalından mı (`f`) yoksa amplitüd kanalından mı (`TVb`) geçiyor, ve ajanlar bu bakımdan birbirinden ayrışıyor mu? `f` kalibrasyon düzeltmesi görmemiş temiz kanaldır. Ayrıntı: [VIZYON.md](VIZYON.md) § Kanal ayrımı.

### Tahmine hazırlayan soru

Gaz geçişinden sonraki erken solunum dinamiği, aynı sıçanın geç dönem kararlı dakika ventilasyonu hakkında bilgi taşır mı?

İlk soru kongrenin, iki soru birlikte LSTM tezinin temelidir.

## Mevcut çalışmadaki eksikler

### 1. Gerçek protokol henüz veriyle bire bir kilitli değil

- Grant, tez önerisi, danışman görüşmesi ve işlenmiş dosyalar arasında grup/hayvan sayısı farklılıkları vardır.
- Grantteki geniş tasarım ile repodaki sekiz grup aynı çalışma kapsamı gibi ele alınmamalıdır.
- Gerçekte kullanılan doz, uygulama zamanı, gaz yüzdesi, faz süresi ve faz sırası tek bir protokol tablosunda doğrulanmamıştır.
- Hangi hayvanların/alt verilerin yayımlanmış bir çalışmada kullanıldığı netleştirilmelidir.

### 2. Ham zaman ekseni güvenilir biçimde ayrıştırılmıyor olabilir

- Negatif zamanlar metin, pozitif zamanlar Excel zaman değeri biçiminde bulunabilmektedir.
- Mevcut ayrıştırıcı pozitif dönemin bir kısmını düşürüyor olabilir.
- Bu hata normoksi/yeniden hipoksi ve geç yanıt pencerelerini yanlış veya eksik gösterebilir.

Bu sorun çözülmeden zaman dinamiği ve LSTM sonucu üretilemez.

### 3. Ham veri ile eski faz özetleri uzlaştırılmamış

- Ham kronik dosyalarda altı grup için 12'şer solunum kaydı görünürken eski işlenmiş özetlerde bazı grupların sayısı daha düşüktür.
- Özellikle `CSH_DMSO` ve eksik IBU fazının nedeni açıklanmamıştır.
- Eski Excel ortalamalarının hangi zaman aralıklarından ve hangi temizleme kurallarıyla üretildiği izlenebilir değildir.

### 4. Faz sınırları henüz kanıtlanmış değil

- Sıfır zamanı ile gerçek gaz değişiminin aynı olup olmadığı kontrol edilmelidir.
- Cihaz/gaz sistemindeki gecikme hesaba katılmalıdır.
- Baseline, erken geçiş, tepe/dip, kararlı dönem ve toparlanma pencereleri veri görülmeden keyfî seçilmemelidir.
- Metabolik ve solunumsal kayıtların zaman eşleşmesi doğrulanmalıdır.

### 5. Veri kalite kuralları yazılı değil

- Artefakt, hareket, cihaz kesintisi ve fizyolojik olarak olanaksız değer kuralları tanımlanmamıştır.
- Dışlama kararlarının sıçan, faz veya zaman noktası düzeyinde nasıl verileceği belli değildir.
- Kör ve tekrar üretilebilir bir kalite kontrol günlüğü yoktur.

### 6. Birincil ve ikincil sonuç hiyerarşisi uygulamada dağınık

- Çok sayıda türetilmiş `Feature_*`, PCA ve kümeleme ana fizyolojik soruyu gölgelemektedir.
- Bazı özelliklerin biyolojik anlamı ve doğrulaması yeterince güçlü değildir.
- Fenotip kümeleri bağımsız biyolojik gerçeklik gibi yorumlanmamalıdır.

Ana hat `MVb`; **kanal ayrımını taşıyan `f` ve `TVb`**; metabolik kontrol olarak `VCO2`; zaman dinamiği için sınırlı ve önceden belirlenmiş ölçütler olacaktır. Kanal ayrımı türetilmiş bir `Feature_*` değildir — doğrudan ölçülen iki kanalın karşılaştırılmasıdır, bu yüzden yukarıdaki uyarının kapsamına girmez.

### 7. Mevcut bazı istatistikler deney tasarımını tam korumuyor

- Klasik tek/iki yönlü ANOVA fazları bağımsız ele alıyorsa sıçan içi bağımlılığı ihlal eder.
- Ana analiz sıçan düzeyini koruyan tekrarlı ölçüm karma modeli olmalıdır.
- Etki büyüklüğü, güven aralığı, önceden belirlenmiş kontrast ve çoklu test düzeltmesi standartlaştırılmalıdır.
- “Anlamlı değil” sonucu eşdeğerlik veya mekanizmanın gereksizliği olarak yorumlanmamalıdır.

### 8. LSTM hedefi ve doğrulama düzeni henüz kilitli değil

- “Erken” ve “geç/kararlı” pencerelerin kesin tanımı yoktur.
- Pencere üretmenin bağımsız örneklem sayısını artırmadığı analiz planına uygulanmalıdır.
- Aynı sıçanın pencerelerinin eğitim ve testte karışmasını önleyecek bölme sistemi kurulmamıştır.
- LSTM'nin karşılaştırılacağı naif ve basit modeller kesinleştirilmemiştir.

### 9. Translasyonel eşleme henüz bir hipotez düzeyinde

- Sıçandaki hangi sinyalin insanda hangi cihaz ve değişkenle ölçüleceği kesin değildir.
- Klinik hedef popülasyon ve anlamlı sonlanım henüz doğrulanmamıştır.
- Bu aşamada yoğun bakım/oksijen dozlama iddiası kurulamaz.

Bu eksik LSTM'yi engellemez; fakat LSTM sonrasında yapılacak insan pilotunu tasarlamak için ayrıca çalışılacaktır.

## Uygulama paketleri

### Paket 1 — Protokol ve veri kökeni

**İşler**

- Tek sayfalık `UYGULANAN_PROTOKOL.md` oluşturmak.
- Her grup için n, ilaç, doz, uygulama yolu/zamanı, hipoksi süresi, ölçüm fazları ve dosya eşlemesini yazmak.
- Planlanan, uygulanan, analiz edilen ve yayımlanan veriyi ayrı sütunlarda göstermek.
- Danışmana sorulacak doğrulama sorularını listelemek.

**Teslim ölçütü**

Bir yabancı araştırmacı her dosyanın hangi hayvan ve deney koşulunu temsil ettiğini anlayabilmelidir.

### Paket 2 — Zaman ayrıştırıcı ve ham veri envanteri

**İşler**

- Metin ve Excel seri zamanı birlikte okuyacak ayrıştırıcıyı düzeltmek.
- Her dosya/sayfa için başlangıç, sıfır ve bitiş zamanı; satır sayısı; örnekleme aralığı; eksik değer oranı üretmek.
- Solunum ve metabolik sayfaları sıçan düzeyinde eşlemek.
- Beklenen 12 sıçan ile bulunan kayıtları karşılaştırmak.

**Teslim ölçütü**

Her kayıtta negatif ve pozitif zamanların kayıpsız okunduğu otomatik test ve envanterle gösterilmelidir.

### Paket 3 — Fazlandırma ve kalite kontrol

**İşler**

- Gaz geçişini protokol, zaman işareti ve varsa gaz kanallarıyla doğrulamak.
- İlk olarak her sıçanın ham `MVb`, `f`, `TVb` ve `VCO2` eğrisini çizmek.
- Artefakt ve dışlama kurallarını sonuçlara bakmadan yazmak.
- Fazları fizyolojik olarak tanımlamak: baseline, erken geçiş, geç/kararlı yanıt ve gerekiyorsa toparlanma.
- Her dışlamayı gerekçesiyle kaydetmek.

**Teslim ölçütü**

Her sıçan için incelenebilir bir kalite kontrol grafiği ve dahil/dışla kararı bulunmalıdır.

### Paket 4 — Eski ve yeni veri uzlaştırması

**İşler**

- Doğrulanmış ham zaman serisinden eski faz tanımlarına karşılık gelen özetleri yeniden hesaplamak.
- Bunları mevcut `data/raw-data` ve pipeline çıktılarıyla sıçan düzeyinde karşılaştırmak.
- Farkları zaman penceresi, dışlama, yuvarlama veya dosya eksikliği olarak açıklamak.

**Teslim ölçütü**

Her sayısal farkın kaynağı açıklanmalı; açıklanamayan eski özet ana analizde kullanılmamalıdır.

### Paket 5 — Önceden belirlenmiş fizyolojik analiz

**İşler**

- Birincil sonuç ve kontrastları analizden önce kilitlemek.
- Faz özetleri için karma model kurmak.
- Zaman dinamiği için az sayıda yorumlanabilir ölçüt çıkarmak.
- Grup etkisini büyüklük ve güven aralığıyla raporlamak.
- **Kanal ayrımını ana sonuç olarak kurmak:** `f` ve `TVb` değişimlerini her ajan için ayrı raporlamak, hangi ajanın hangi kanaldan etki ettiğini tabloya dökmek. `VCO2` ile metabolik katkıyı ayırmak.
- Her sonucun temiz kanala mı (`f`, `VCO2`) yoksa düzeltilmiş kanala mı (`TVb`, `MVb`) dayandığını yazmak; düzeltilmiş kanala dayanan sonuçları katsayısız hâliyle de vermek.
- Duyarlılık analizlerini ana sonuçtan ayırmak.

**Teslim ölçütü**

Aynı doğrulanmış veri ve analiz planı hem kongre bulgularını hem LSTM hedef tanımını üretmelidir.

### Paket 6 — Kongre çıktısı

**İşler**

- Sonuç çıkmadan önce anlatı iskeletini kurmak.
- İki veya üç ana bulguyu seçmek.
- Mekanizma kanıtı olmayan yerde mekanizma dili kullanmamak.
- Yayımlanmış veri çakışmasını ve etik bilgiyi doğrulamak.

**Teslim ölçütü**

Sözlü bildiri, LSTM olmadan da tamamlanmış bir fizyoloji çalışması olarak savunulabilmelidir.

### Paket 7 — LSTM'ye devir paketi

**İşler**

- Temiz zaman serisi matrisi ve sıçan kimliklerini dondurmak.
- Erken gözlem ve geç hedef pencerelerini Aşama 5 bulgularıyla gerekçelendirmek.
- Girdi değişkenlerini ve birincil tahmin hedefini kilitlemek.
- Sıçan düzeyinde veri bölme planı hazırlamak.
- Naif, doğrusal/ridge, ağaç tabanlı ve LSTM model sırasını tanımlamak.

**Teslim ölçütü**

Modelleme ekibi ham Excel'e veya öznel faz seçimine geri dönmeden, sürümlenmiş bir veri seti ve analiz sözleşmesiyle çalışmaya başlayabilmelidir.

## İlk uygulanacak sıra

1. Protokol/doz/faz ve yayımlanma durumunu danışmanla doğrulayacak tabloyu hazırlamak.
2. Ham zaman ayrıştırıcısını düzeltmek ve otomatik test etmek.
3. Tüm sıçanlar için veri envanteri ve ham kalite kontrol grafikleri üretmek.
4. Faz sınırlarını doğrulamak.
5. Eski faz özetleriyle yeni hesapları uzlaştırmak.
6. Ana fizyolojik analiz planını kilitleyip çalıştırmak.
7. Kongre çıktısını hazırlamak.
8. Aynı doğrulanmış veri temelini LSTM'ye devretmek.

## Bu aşamanın bittiğini nasıl anlayacağız?

LSTM öncesi hazırlık ancak aşağıdakilerin tümü sağlandığında tamamlanır:

- Uygulanan protokol ve veri kökeni belgelidir.
- Zaman ekseni ve fazlar doğrulanmıştır.
- Her sıçanın kalite durumu ve dışlama gerekçesi bellidir.
- Eski-yeni özet farkları açıklanmıştır.
- Birincil fizyolojik sonuç ve analiz planı kilitlidir.
- Kongre bulguları yeniden üretilebilirdir.
- LSTM'nin erken girdisi ve geç hedefi fizyolojik gerekçeyle tanımlıdır.
- Sıçan düzeyinde doğrulama ve basit model karşılaştırması hazırdır.
