# Tezin Kuzey Yıldızı

Bu vizyonun çalışma aşamaları ve karar kapıları [YOL_HARITASI.md](YOL_HARITASI.md) belgesinde tanımlanmıştır.

## Merkez soru

**Elimdeki deneysel verileri fizyolojik olarak en doğru ve en verimli biçimde nasıl değerlendirebilirim; bu verilerden ürettiğim bilgi, gelecekte klinikte insana nasıl dokunabilir?**

Bu çalışma, kronik hipoksiye ve farmakolojik müdahalelere maruz bırakılmış sıçanların tüm-vücut pletismografisi (WBP) zaman serilerinden solunum uyumunun dinamiklerini anlamayı hedefler. Temel amaç yalnızca gruplar arasında fark bulmak veya bir yapay zekâ modeli kurmak değildir. Amaç:

1. Hipoksi sırasında solunum yanıtının zaman içinde nasıl oluştuğunu ve kararlı hâle geldiğini göstermek,
2. Bu dinamiğin farklı farmakolojik müdahalelerle nasıl değiştiğini fizyolojik olarak açıklamak,
3. Bu değişimin **hangi solunum kanalı üzerinden** gerçekleştiğini ayırt etmek — ritim (frekans) mı, amplitüd (tidal hacim) mi,
4. Erken solunum örüntülerinin daha sonraki ventilatuvar yanıt hakkında öngörü sağlayıp sağlamadığını sınamak,
5. Elde edilen bulguları, daha sonra insan verilerinde test edilebilecek hipotezlere ve aday göstergelere dönüştürmektir.

## Tezin konumu

Bu tez, gerçek bir hayvan deneyini “sanala taşımak”tan çok, deney sırasında üretilmiş fakat faz ortalamalarında kaybolabilecek zamansal bilgiyi görünür hâle getirmektedir. Katma değer; biyolojik protokol ile güvenilir istatistiksel/zamansal modelleme arasında bir çeviri katmanı kurmaktır.

Çalışmanın bilimsel kimliği en yalın biçimde şöyledir:

> Kronik hipoksi altında farklı farmakolojik müdahalelere maruz bırakılan sıçanların pletismografi zaman serilerini analiz ederek müdahalelerin ventilatuvar geçiş dinamiklerini **hangi solunum kanalı üzerinden** değiştirdiğini ve erken solunum yanıtından geç dönem dakika ventilasyonunun tahmin edilip edilemeyeceğini araştırıyorum.

## İnsana uzanan çeviri yolu

Bu hayvan verisi tek başına klinik bir karar aracı üretmez. Kurulabilecek savunulabilir çeviri zinciri şudur:

**Hayvan WBP zaman serisi → solunum uyum dinamiği → erken öngörü sinyali / aday gösterge → bağımsız insan verisinde doğrulama → olası klinik kullanım**

Uzun vadeli klinik karşılık; hipoksiye uyum kapasitesinin daha erken tanınması, riskli veya yetersiz yanıt örüntülerinin belirlenmesi ve oksijen/izlem stratejilerinin kişiselleştirilmesine bilimsel zemin sağlamaktır. Bunlar bu tezin doğrudan çıktısı değil, insan çalışmalarında doğrulanması gereken gelecek hedefleridir. Klinik fayda ve gerçek bir kullanıcı ihtiyacı doğrulanırsa bu bilgi somut bir ürüne, ürün de onu sürdürülebilir biçimde ulaştıracak bir şirkete dönüşebilir.

## Yayın değil, çeviri basamağı

Makale, bildiri veya tez bu çalışmanın nihai amacı değil; üretilen bilginin bilimsel denetimden geçtiği ara çıktılardır. Bir analiz yalnızca gruplar arasında anlamlı fark göstermesiyle tamamlanmış sayılmayacaktır. Bulguyla birlikte şu üç unsur da açıkça kurulmalıdır:

1. Bulgudan çıkan biyolojik/fizyolojik önerme,
2. Bu önermenin insanda hangi ölçülebilir karşılığının bulunabileceği,
3. Önermeyi insanlarda sınayacak bir sonraki doğrulama çalışmasının taslağı.

Çalışmanın gerçek dünyaya ulaşması uzun ve çok basamaklı olabilir. Bu tez bütün zinciri tamamladığını iddia etmeyecek; fakat zincirde kendisinden sonraki adımı belirsiz bırakmayacaktır.

## Beklenen üç somut çıktı

### 1. Bilimsel çıktı

Hipoksik solunum uyumunun zaman içindeki örüntüsünü ve farmakolojik müdahalelerin bu örüntüyü nasıl değiştirdiğini, dakika ventilasyonu merkezinde açıklamak; bu değişimin **ritim mi amplitüd mü kanalından geçtiğini** ajan ajan ayırt etmek.

### 2. Yöntemsel çıktı

Erken dönem solunum verilerinin geç dönem ventilatuvar yanıtı öngörüp öngöremediğini; basit referans modelleriyle karşılaştırılmış, veri sızıntısı içermeyen ve sıçan düzeyinde doğrulanmış bir yöntemle sınamak.

### 3. Translasyonel çıktı

Hayvanda belirlenen aday zamansal göstergenin insandaki olası karşılığını, ölçüm yöntemini, hedef popülasyonu, birincil sonlanımı ve doğrulama ölçütünü tanımlayan uygulanabilir bir insan pilot çalışma çerçevesi oluşturmak.

## Kanal ayrımı — tezin nörobilim ekseni

*(31 Ağustos 2026 kararı. Bu eksen fizyolojik omurganın yerine geçmez, onun bir kademe altına iner.)*

Dakika ventilasyonu iki bileşenin çarpımıdır: `MVb = f × TVb`. Aynı ventilasyon artışına iki farklı yoldan ulaşılabilir — daha sık nefes alarak ya da daha derin nefes alarak. Faz ortalaması bu ikisini birbirine karıştırır.

Bu ayrım nörobilimsel olarak boş değildir: solunum ritmini üreten devre ile inspiratuvar amplitüdü belirleyen yol aynı değildir. Elimizdeki dört ajan dört ayrı sinyal sistemini hedefliyor — ketanserin 5-HT2, SB-269970 5-HT7, istradefylline adenozin A2A, ibuprofen siklooksijenaz. Dolayısıyla sorulabilecek soru şudur:

> **Hangi farmakolojik blokaj ritim kanalını, hangisi amplitüd kanalını değiştiriyor; ve bu ayrışma kronik hipoksi boyunca zaman içinde nasıl kuruluyor?**

### Neden bu eksen veriyle uyumlu

Kalibrasyon düzeltmesi yalnızca `MVb` ve `TVb` kanallarına uygulanmıştır; `f` ve `VCO2` kanallarına **hiçbir grupta dokunulmamıştır** (`src/build_from_raw.py`). Yani:

- **Frekans temiz kanaldır** ve aynı zamanda ritim üretecine en yakın çıktıdır.
- **VCO2 temizdir**; ventilasyon değişiminin metabolik talep ile açıklanıp açıklanamayacağını sınamaya izin verir. Metabolik talep sabitken ventilasyon değişiyorsa değişim santraldir.
- `TVb` ve `MVb` kirli kanallardır; bu kanallara dayanan her birincil sonuç duyarlılık analiziyle birlikte raporlanır.

### Kalibrasyon gerçeği — kapandı

*(31 Ağustos 2026, danışman beyanı)* Cihaz kalibrasyon kaydı **bulunamayacaktır ve danışman gerekli görmemektedir.** `_PI` katsayıları kalıcı olarak türetilmiş değerlerdir (CSH_IST ilk 8 / son 4 oranından; alt kümeler arası fark istatistiksel olarak anlamlı değil, p=0,116).

Bunun bağlayıcı sonucu: **gruplar arası mutlak hacim karşılaştırması tezin ana iddiası olamaz.** Ağırlık, temiz kanallara ve grup içi zamansal dinamiğe kayar. Katsayıların varlığı yöntemde açıkça beyan edilir; birincil sonuçlar katsayılı ve katsayısız olarak birlikte verilir.

### Bu eksenin iddia sınırı

Kanal ayrışması **çıktı düzeyinde** bir gözlemdir. "Frekans yolu etkilenmiştir" denebilir; "preBötzinger kompleksi inhibe olmuştur" **denemez** — WBP devreyi değil, devrenin çıktısını ölçer. Devre adları hipotez üretmek için kullanılır, sonuç beyan etmek için değil.

## Analitik öncelikler

- Bağımsız deney birimi sıçandır; zaman pencereleri örneklem sayısını yapay biçimde artırmaz.
- Birincil fizyolojik sonuç dakika ventilasyonudur (`MVb`).
- Solunum frekansı (`f`) ve tidal hacim (`TVb`) MVb değişiminin bileşenlerini açıklar; **kanal ayrımı bu iki bileşenin ilaç grubuna göre ayrı ayrı raporlanmasıyla kurulur** ve destekleyici değil taşıyıcı bir bulgudur.
- Temiz kanal (`f`, `VCO2`) ile kalibrasyon düzeltmesi uygulanmış kanal (`TVb`, `MVb`) her sonuçta ayırt edilir; hangisine dayanıldığı yazılır.
- `Ti`, `Te` ve uygun diğer WBP değişkenleri geçiş dinamiğini destekleyici olarak incelenir.
- `VCO2`, ventilasyon değişiminin metabolik taleple açıklanıp açıklanamayacağını değerlendiren destekleyici değişkendir.
- Tekrarlı ölçümler, sıçan içi bağımlılığı koruyan karma modellerle analiz edilir.
- Zaman serisinde erken eğim, tepe/dip, toparlanma veya kararlılaşma süresi, geç dönem ortalaması ve eğri altındaki alan gibi fizyolojik olarak yorumlanabilir çıktılar önceliklidir.
- Tahmin probleminde hedef, erken dönem verisinden görülmemiş bir sıçanın geç dönem MVb yanıtını öngörmektir.
- Basit modeller referans alınmadan LSTM üstün kabul edilmez; doğrulama sıçan düzeyinde yapılır.
- Fenotip sınıflandırması zorunlu değildir ve bağımsız biyolojik dayanak olmadan kümeler klinik fenotip olarak adlandırılmaz.

## İddia sınırı

Bu veriyle:

- doğrudan insanda etkinlik,
- klinik tanı veya tedavi önerisi,
- kişiselleştirilmiş oksijen dozunun belirlenmesi,
- dijital ikiz,
- moleküler/nöral mekanizmanın doğrudan kanıtlanması — **kanal ayrımı buna aykırı değildir:** ayrışma çıktı düzeyinde raporlanır, devre düzeyinde kanıt olarak sunulmaz

iddia edilmeyecektir.

Bu veriyle savunulabilecek katkı; hipoksik ventilatuvar uyumun zamansal ve farmakolojik örüntülerini göstermek, erken öngörü olasılığını sınamak ve insan çalışmalarına taşınabilecek açık hipotezler üretmektir.

## Karar filtresi

Bundan sonraki her analiz, özellik ve model için şu sorular sorulacaktır:

1. Merkez fizyolojik soruya cevap veriyor mu?
2. Sıçan düzeyindeki bağımsızlığı ve deney tasarımını koruyor mu?
3. Faz ortalamalarının göstermediği gerçek bir bilgi ekliyor mu?
4. Sonucu fizyolojik olarak açıklayabiliyor muyuz?
5. İnsana aktarım iddiası verinin izin verdiği sınırlar içinde mi?
6. Daha basit bir yöntem aynı cevabı veriyorsa karmaşık yöntem gerekli mi?
7. Bulgudan sonra yapılacak insan doğrulama adımını tarif edebiliyor muyuz?
8. Temiz kanala mı, kalibrasyon düzeltmesi uygulanmış kanala mı dayanıyor — ve bu yazıldı mı?

Bu sorulardan geçmeyen analiz, teknik olarak yapılabilir olsa bile tezin ana hattına alınmayacaktır.
