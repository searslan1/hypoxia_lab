# Tezin Kuzey Yıldızı

Bu vizyonun çalışma aşamaları ve karar kapıları [YOL_HARITASI.md](YOL_HARITASI.md) belgesinde tanımlanmıştır.

## Merkez soru

**Elimdeki deneysel verileri fizyolojik olarak en doğru ve en verimli biçimde nasıl değerlendirebilirim; bu verilerden ürettiğim bilgi, gelecekte klinikte insana nasıl dokunabilir?**

Bu çalışma, kronik hipoksiye ve farmakolojik müdahalelere maruz bırakılmış sıçanların tüm-vücut pletismografisi (WBP) zaman serilerinden solunum uyumunun dinamiklerini anlamayı hedefler. Temel amaç yalnızca gruplar arasında fark bulmak veya bir yapay zekâ modeli kurmak değildir. Amaç:

1. Hipoksi sırasında solunum yanıtının zaman içinde nasıl oluştuğunu ve kararlı hâle geldiğini göstermek,
2. Bu dinamiğin farklı farmakolojik müdahalelerle nasıl değiştiğini fizyolojik olarak açıklamak,
3. Erken solunum örüntülerinin daha sonraki ventilatuvar yanıt hakkında öngörü sağlayıp sağlamadığını sınamak,
4. Elde edilen bulguları, daha sonra insan verilerinde test edilebilecek hipotezlere ve aday göstergelere dönüştürmektir.

## Tezin konumu

Bu tez, gerçek bir hayvan deneyini “sanala taşımak”tan çok, deney sırasında üretilmiş fakat faz ortalamalarında kaybolabilecek zamansal bilgiyi görünür hâle getirmektedir. Katma değer; biyolojik protokol ile güvenilir istatistiksel/zamansal modelleme arasında bir çeviri katmanı kurmaktır.

Çalışmanın bilimsel kimliği en yalın biçimde şöyledir:

> Kronik hipoksi altında farklı farmakolojik müdahalelere maruz bırakılan sıçanların pletismografi zaman serilerini analiz ederek müdahalelerin ventilatuvar geçiş dinamiklerini nasıl değiştirdiğini ve erken solunum yanıtından geç dönem dakika ventilasyonunun tahmin edilip edilemeyeceğini araştırıyorum.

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

Hipoksik solunum uyumunun zaman içindeki örüntüsünü ve farmakolojik müdahalelerin bu örüntüyü nasıl değiştirdiğini, dakika ventilasyonu merkezinde açıklamak.

### 2. Yöntemsel çıktı

Erken dönem solunum verilerinin geç dönem ventilatuvar yanıtı öngörüp öngöremediğini; basit referans modelleriyle karşılaştırılmış, veri sızıntısı içermeyen ve sıçan düzeyinde doğrulanmış bir yöntemle sınamak.

### 3. Translasyonel çıktı

Hayvanda belirlenen aday zamansal göstergenin insandaki olası karşılığını, ölçüm yöntemini, hedef popülasyonu, birincil sonlanımı ve doğrulama ölçütünü tanımlayan uygulanabilir bir insan pilot çalışma çerçevesi oluşturmak.

## Analitik öncelikler

- Bağımsız deney birimi sıçandır; zaman pencereleri örneklem sayısını yapay biçimde artırmaz.
- Birincil fizyolojik sonuç dakika ventilasyonudur (`MVb`).
- Solunum frekansı (`f`) ve tidal hacim (`TVb`) MVb değişiminin bileşenlerini açıklar.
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
- moleküler/nöral mekanizmanın doğrudan kanıtlanması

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

Bu sorulardan geçmeyen analiz, teknik olarak yapılabilir olsa bile tezin ana hattına alınmayacaktır.
