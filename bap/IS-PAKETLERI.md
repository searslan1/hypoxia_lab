# BAP çalışma takvimi — iş paketleri (v2)

**Proje:** BAPSİS 16216 · **Alan:** Çalışma Takvimi
**Bu sürüm:** 31 Ağustos 2026 · **Kaynak belge burasıdır**, BAPSİS ekranı bunun türevidir.
**Dayanak:** `KARARLAR.md` K-07 (kanal ayrımı ana soru) · K-12 (özet v2) · K-14 (Erdal çıkarıldı) ·
`YOL_HARITASI.md` Aşama 0-2 · `LSTM_ONCESI_HAZIRLIK.md` uygulama paketleri.

⚠️ **Süre varsayımı: 12 ay.** Genel Bilgiler ekranında 12 seçili ve özet metni buna göre yazıldı.
Tez normal bitişi 15.11.2026; süre danışmanla görüşülecek. Karar değişirse ay dağılımı yeniden
ölçeklenir, paketlerin sırası ve içeriği değişmez.

## Özet metniyle eşleşme (bozulmamalı)

`bap/OZET-v2.md` şu dört aşamayı ilan ediyor. İş paketleri bunları ikişere bölerek karşılar:

| Özetteki aşama | Süre | Karşılayan iş paketleri |
|---|---|---|
| Veri ve protokol doğrulaması | 2 ay | İP1 |
| Faz geçiş dinamiğinin karma modellerle analizi + kanal ayrımının ajan bazında raporlanması | 4 ay | İP2 + İP3 |
| Tahmin hattının kurulması ve model karşılaştırması | 4 ay | İP4 + İP5 |
| Bulguların yazıma dönüştürülmesi | 2 ay | İP6 |

## İş paketleri

### İP1 · Veri kökeni, protokol ve zaman ekseninin doğrulanması
**Ay 1-2**

Uygulanan protokolün (grup, n, doz, gaz yüzdesi, faz süresi ve sırası) tek tabloda kilitlenmesi.
Ham WBP kayıtlarında negatif ve pozitif zamanların kayıpsız okunduğunun otomatik testle gösterilmesi.
Her sıçanın dosya-grup-faz eşlemesinin ve dışlama günlüğünün oluşturulması. Kalibrasyon
düzeltmesinin hangi kanallara ve hangi gruplara uygulandığının belgelenmesi (K-06).

**Çıktı:** Sürümlenmiş analiz veri seti, veri sözlüğü, dışlama günlüğü, geçen testler.
**Ölçüt:** Bir yabancı araştırmacı her dosyanın hangi hayvan ve koşulu temsil ettiğini anlayabilmeli.

### İP2 · Faz geçiş dinamiğinin karma modellerle analizi
**Ay 3-4**

Sıçan içi tekrarlı ölçümü koruyan karma modellerle faz etkilerinin ve grup × faz etkileşiminin
çözümlenmesi. Önceden belirlenmiş kontrastlar, etki büyüklüğü, güven aralığı ve çoklu test
düzeltmesi. Zaman dinamiğinde kazanç (yanıtın büyüklüğü) ile kinetiğin (kurulma hızı) ayrı
raporlanması.

**Çıktı:** Birincil analiz tabloları, model tanılamaları.
**Ölçüt:** Analiz planı sonuç görülmeden kilitlenmiş olmalı.

### İP3 · Kanal ayrımı — ritim ve amplitüd yanıtlarının ajan bazında ayrıştırılması
**Ay 5-6** · 🔴 **projenin taşıyıcı bulgusu**

Solunum frekansı ve tidal hacim yanıtlarının her farmakolojik grup için ayrı ayrı çözümlenmesi;
hangi blokajın ritim, hangisinin amplitüd kanalını değiştirdiğinin tabloya dökülmesi. `VCO2` ile
metabolik katkının ayrıştırılması: metabolik talep sabitken ventilasyon değişiyorsa değişimin
santral olduğunun gösterilmesi. Temiz kanal (`f`, `VCO2`) ile düzeltilmiş kanal (`TVb`, `MVb`)
sonuçlarının ayrı işaretlenmesi ve düzeltilmiş kanala dayanan bulguların katsayısız olarak da
verilmesi (K-06).

**Çıktı:** Ajan × kanal etki tablosu, duyarlılık analizi.
**Ölçüt:** Her sonuç hangi kanala dayandığı belirtilerek raporlanmış olmalı. Yorum çıktı düzeyinde kalır; devre düzeyinde kanıt iddia edilmez (K-08).

### İP4 · Tahmin hedefinin tanımı ve referans modeller
**Ay 7-8**

Erken gözlem penceresi ile geç dönem hedef penceresinin İP2-İP3 bulgularına dayanarak fizyolojik
gerekçeyle tanımlanması. Sıçan düzeyinde, örtüşen pencerelerin farklı bölümlere düşmesini
engelleyen bölme düzeninin (GroupKFold) kurulması. Naif tahmin ve doğrusal/ridge referans
modellerinin çalıştırılması.

**Çıktı:** Kilitli hedef tanımı, bölme planı, referans model performansları.
**Ölçüt:** Ön işleme yalnız eğitim verisinde öğrenilmiş, sızıntı testi geçmiş olmalı.

### İP5 · LSTM ve model karşılaştırması
**Ay 9-10**

Ağaç tabanlı model ve küçük, düzenlileştirilmiş LSTM'in **referans modellerle aynı veri
bölmelerinde** karşılaştırılması. MAE/RMSE yanında kalibrasyon, hata dağılımı ve grup bazlı
performansın incelenmesi. Erken frekans örüntüsü ile erken hacim örüntüsünün öngörü katkısının
ayrı değerlendirilmesi (kanal sorusunun tahmin tarafındaki karşılığı).

**Çıktı:** Adil model karşılaştırma tablosu, hata analizi.
**Ölçüt:** LSTM basit modellerden üstün değilse basit model tercih edilir; bu bir başarısızlık sayılmaz.

### İP6 · Duyarlılık analizleri ve bulguların sentezi
**Ay 11-12**

Birincil sonuçların makul alternatif kararlar altında korunup korunmadığının sınanması. Bulguların
fizyolojik yorumu, literatürle karşılaştırılması ve iddia sınırının uygulanması. İnsan
çalışmalarında sınanabilecek aday göstergenin tanımlanması. Bilimsel çıktının hazırlanması.

**Çıktı:** Duyarlılık raporu, sentez, aday gösterge tanımı, yayın taslağı.
**Ölçüt:** Her ana bulgu için "bir sonraki doğrulama çalışması" yazılı olarak tanımlanmış olmalı.

⚠️ Form kuralı: gelişme ve sonuç raporu hazırlığı **ayrı iş paketi olarak gösterilmez** — proje
çalışmalarına paralel yürütülür. Bu paket rapor yazımı değil, analiz ve sentez paketidir.

## Sorumlu araştırmacılar ve katkı yüzdeleri

Ekip: Dr. Öğr. Üyesi Kemal Erdem Başaran (yürütücü) · Şefika Arslan (araştırmacı).
Erdal Gümüş K-14 ile çıkarıldı; eski dağılımdaki payları yeniden dağıtıldı.

| İP | Şefika Arslan | K. E. Başaran | Gerekçe |
|---|---|---|---|
| 1 | %70 | %30 | Uygulanan protokol bilgisi yürütücüde |
| 2 | %75 | %25 | Analiz Şefika'da, tasarım yorumu yürütücüde |
| 3 | %75 | %25 | Taşıyıcı bulgu; fizyolojik yorum ortak |
| 4 | %85 | %15 | Teknik kurulum Şefika'da |
| 5 | %85 | %15 | Modelleme Şefika'da |
| 6 | %70 | %30 | Sentez ve iddia sınırı ortak |

*(Yüzdeler öneridir; danışman onayıyla değişebilir.)*

## v1'den ne değişti

| v1 iş paketi | Durum |
|---|---|
| İP1 Veri Hazırlığı, Ön İşleme ve Öznitelik Mühendisliği | Korundu ve daraltıldı → yeni İP1 (öznitelik mühendisliği çıktı) |
| İP2 Biyodinamik Özniteliklerin Hesaplanması (Sample Entropy, Irregularity Score) | **Düştü** — fenotip omurgasıyla birlikte (K-04) |
| İP3 Deep Learning (LSTM) Model Tasarımı ve Eğitimi | **Küçüldü** → yeni İP5'in bir parçası; LSTM artık omurga değil, aday |
| İP4 Model Eğitim Süreçleri ve Performans Metrikleri | Birleşti → yeni İP4-İP5 |
| İP5 Model Validasyonu ve Açıklanabilir AI (XAI) | **Düştü** — XAI çerçeveden çıktı (K-12) |
| İP6 Karar Akış Şeması ve Akademik Yayına Hazırlık | Yeniden tanımlandı → yeni İP6; "karar akış şeması" eski çerçeve kalıntısıydı |
| — | **YENİ İP2** faz geçiş dinamiği — v1'de fizyolojik analiz iş paketi hiç yoktu |
| — | **YENİ İP3** kanal ayrımı — projenin yeni taşıyıcı bulgusu |
