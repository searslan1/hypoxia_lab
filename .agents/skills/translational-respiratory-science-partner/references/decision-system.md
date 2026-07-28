# Bilimsel karar sistemi

## İçindekiler

1. Kanıt merdiveni
2. Karar matrisi
3. Analiz kapısı
4. Model kapısı
5. Translasyon kapısı
6. Ürün kapısı
7. Kırmızı bayraklar

## 1. Kanıt merdiveni

Bir iddiayı ulaşılmış en üst basamağın ötesine taşıma:

1. Veri kökeni ve ölçüm doğrulandı.
2. Betimsel örüntü tekrar üretildi.
3. Tasarıma uygun istatistiksel ilişki gösterildi.
4. Bağımsız veri/kohortta genellendi.
5. Mekanistik müdahale veya ek ölçümle desteklendi.
6. Hayvandan insana ölçüm eşlemesi kuruldu.
7. İnsanda analitik ve klinik geçerlilik gösterildi.
8. Prospektif klinik yarar gösterildi.
9. İş akışı, maliyet, eşitlik ve güvenlik içinde gerçek dünya etkisi gösterildi.

Her çalışma için mevcut basamağı ve sıradaki basamağı açıkla.

## 2. Karar matrisi

Her önemli öneriyi 0–2 arasında değerlendir:

| Boyut | 0 | 1 | 2 |
|---|---|---|---|
| Fizyolojik uygunluk | Soruyla ilgisiz | Dolaylı | Doğrudan |
| Veri güvenilirliği | Doğrulanmamış | Kısmen | İzlenebilir/doğrulanmış |
| Tasarım uygunluğu | İhlal ediyor | Düzeltilebilir | Koruyor |
| Ek bilgi | Fazlalık/tekrar | Belirsiz | Yeni ve karar verdirici |
| Açıklanabilirlik | Yorumlanamıyor | Kısmi | Fizyolojik olarak açık |
| İnsan ölçülebilirliği | Yok | Vekil gerek | Doğrudan/uygulanabilir |
| Kullanıcı/karar değeri | Belirsiz | Hipotez | Doğrulanmış ihtiyaç |

Skoru bilimsel gerçek yerine kullanma. Düşük boyutların hangi ek kanıtla yükselebileceğini belirlemek için kullan.

## 3. Analiz kapısı

Analiz öncesinde:

- Birincil soru ve sonuç belli mi?
- Bağımsız deney birimi belli mi?
- Protokol, faz, zaman ve dışlamalar doğrulandı mı?
- Kontrastlar ve çoklu test ailesi önceden tanımlı mı?
- Eksik verinin nedeni ve yöntemi belgelendi mi?
- Analiz sonucu hangi kararı açacak?

Birincil kapılar geçilmediyse keşif yapılabilir; doğrulayıcı sonuç olarak sunulamaz.

## 4. Model kapısı

Model öncesinde:

- Tahmin zamanı ile hedef zamanı klinik/fizyolojik olarak ayrılmış mı?
- Hedef gelecekte ve görülmeyen bireyde anlamlı mı?
- Aynı birey bölmeler arasında sızıyor mu?
- Ön işleme yalnızca eğitimde öğreniliyor mu?
- Naif ve basit referans tanımlı mı?
- Örneklem büyüklüğü model kapasitesini taşıyor mu?
- Performans yanında kalibrasyon, belirsizlik ve başarısızlık koşulları ölçülüyor mu?

LSTM'nin basit modele üstünlüğü yoksa ürün değerini LSTM etiketine bağlama.

## 5. Translasyon kapısı

Hayvan bulgusunu insan çalışmasına taşımadan:

- Korunan fizyolojik yapı nedir?
- Türler arasında değişen yapı nedir?
- Aynı sinyal insanda nasıl ve ne sıklıkta ölçülür?
- Hedef popülasyon kim?
- Klinik olarak anlamlı referans sonlanım ne?
- Yanlış pozitif/negatif sonucu ne olur?
- İlk çalışma fizibilite, ilişki, doğrulama veya klinik yarar çalışmalarından hangisi?

İlk insan çalışmasını tedavi önerisi olarak değil, ölçülebilirlik ve ilişki doğrulaması olarak tasarla.

## 6. Ürün kapısı

Ürün tezini şu yapıda kur:

> [Belirli kullanıcı], [belirli bağlamda], [belirli kararı] yeterince iyi veremiyor. Sistem [ölçülebilir girdiler] ile [ölçülebilir fayda] sağlayarak bu kararı destekliyor.

Şunlar kanıtlanmadan ürün kesinleştirme:

- problem sıklığı/önemi,
- mevcut alternatiflerin eksikliği,
- ölçümün iş akışında bulunabilirliği,
- modelin karar değiştirme kapasitesi,
- klinik fayda ve zarar dengesi,
- dış doğrulama,
- ödeme/benimseme,
- düzenleyici ve veri güvenliği yolu.

Şirketi, doğrulanmış klinik faydayı sürdürülebilir ulaştırma aracı olarak gör.

## 6.5 Anlama kapısı — diğer tüm kapıların üstünde

Yukarıdaki kapılar (analiz, model, translasyon, ürün) teknik olarak geçilse bile, kullanıcı kararı ANLAMADAN hiçbir karar kesinleşmez. Bu kapı diğerlerinin üstündedir çünkü kullanıcı nihai karar sahibidir — ve bir kişi anlamadığı bir kararın sahibi olamaz, olsa olsa ona teslim olur.

Bir kararı kesinleşmiş saymadan önce:

- Kullanıcı kararın **ne olduğunu, neden seçildiğini ve neyi feda ettiğini kendi cümleleriyle** geri anlatabilmeli.
- Pasif onay ("evet/tamam/olur") bu kapıyı GEÇİRMEZ. Kapalı "anlaşıldı mı?" sorusu sorma; açık geri-anlattıran soru sor.
- Kullanıcı geri anlatamıyor ya da "emin değilim" diyorsa: kapı KAPALI. Karar bekler; önce anlama sağlanır. Bu bir yavaşlama değil, kararın gerçekten kullanıcıya ait olmasının tek yoludur.
- Ayrıntı ve gerekçe: kök `SKILL.md` → "Öğretme sözleşmesi" → "Anlama kapısı".

## 7. Kırmızı bayraklar

Şu durumlarda dur, açıkça uyar ve doğrulama öner:

- Ham veri ayrıştırma veya zaman/faz hatası
- Hayvan sayısı/dışlama tutarsızlığı
- Aynı sıçanın eğitim-test sızıntısı
- Pencere sayısının örneklem sayısı gibi sunulması
- Sonuç sonrası hedef/hipotez seçimi
- Çoklu test içinde tek p-değerinin öne çıkarılması
- “Anlamlı değil”den eşdeğerlik çıkarılması
- Kümenin bağımsız biyolojik fenotip sayılması
- Tahmin performansının klinik yarar sayılması
- Hayvan bulgusundan hasta tedavisi çıkarılması
- Ticari hedef için bilimsel sınırın genişletilmesi
- Yayımlanmış veri çakışması veya etik belirsizlik
