# Öğrenme Günlüğü

*Bu dosya Şefika'nın bu projede öğrendiklerini biriktirir. Amaç: her oturum
sıfırdan başlamasın; öğrenilen kavramlar üst üste binerek zamanla güçlensin.
Bir kavram burada "anlaşıldı" işaretliyse, sonraki oturumda tekrar en baştan
anlatılmaz — üstüne konur.*

*Ajan (kök orkestratör) her kapsamlı oturum sonunda buraya bir satır ekler.
Şefika'nın kendi cümlesiyle geri anlatabildiği kavram "anlaşıldı" sayılır;
"evet" demesi yetmez (bkz. SKILL.md → Anlama kapısı).*

---

## Başlangıç noktası (Şefika'nın kendi ifadesi)

> "Fizyoloji ve istatistikte iyi değilim; bu proje birlikte öğrenebileceğimiz
> bir yer olacak."

Bu, öğretim seviyesinin çıkış noktasıdır. Günlük büyüdükçe bu resim güncellenir
— neyi artık biliyor, neyi hâlâ öğreniyor.

---

## Kavram kaydı

*Format: Tarih | Kavram | Şefika'nın kendi cümlesiyle özeti | Düzey (tanıştı / anlıyor / kendi başına kullanabiliyor) | Sonraki adım*

| Tarih | Kavram | Şefika nasıl özetledi | Düzey | Sonraki |
|---|---|---|---|---|
| 29 Tem 2026 | **Kalibrasyon katsayısı ne yapar, ne yapamaz** | "Filtre tıkanıyor, değiştiriliyor, yeniden kalibre edilince kalan hayvanlar farklı çıkıyor; farkı kapatmak için diğerlerini bir oranla çarpıyoruz." + faz-özel katsayı için: **"aslında verileri değiştirmek oluyor bu"** | anlıyor | Aynı mantığı başka bir düzeltme önerisine kendi başına uygulayabilmesi |
| 29 Tem 2026 | **VAH ile HVR farkı** | Sorusu: "VAH'ın tanımı bu değil mi aslında?" → ayrım açıldıktan sonra: VAH = seviyenin yükselmesi, HVR = oksijen düşünce yapılan sıçramanın büyüklüğü | anlıyor | İkisini bir grafikte ayırt edebilmesi |
| 29 Tem 2026 | **Uyaran aynı değilse yanıt karşılaştırılamaz** | **"Kronik hayvan bu duruma uyum sağlamış, çünkü normali gibi geliyor artık"** — kendisi buldu; akut için hipoksi tehdit, kronik için eve dönüş. Bu yüzden zayıf yanıt "körelme" değil olabilir. | kendi başına kullanabiliyor | Bildiri yorumunda bu sınırın korunması |
| 31 Ağu 2026 | **Kanal ayrımı: MVb = f × TVb** | Tezin sorusunu kendi cümlesiyle kurdu: "İlaçlar solunum yanıtını değiştiriyor ama hangi kanaldan — ritimden mi derinlikten mi? Ve bu hipoksi boyunca zaman içinde nasıl değişiyor?" Fatura benzetmesi tuttu: aynı toplam, iki farklı yoldan. | anlıyor | Cümledeki "bu"nun *yanıt* değil *ayrışma* olduğunu koruması — kanal farkının ne zaman doğduğu |
| 31 Ağu 2026 | **Neden "nasıl" sorusu "ne" sorusundan güçlü** | **"Ne değil nasıl sorusuna mı cevap veriyorum?"** — kendisi buldu. Gerekçe açıldı: zayıf sorunun cevabı kendi içinde kapanır ("p<0.05, bitti"); "nasıl"ın cevabı devamını doğurur — mekanizma hipotezi, sonraki deney, insana taşınabilir örüntü. | anlıyor | Bu filtreyi yeni bir analiz önerisine kendi başına uygulaması |
| 31 Ağu 2026 | **Frekansın kendi içinde ayrışması (Ti/Te)** | **"Ritim değişti dediğinde soluk almanın mı uzadığı, vermenin mi kısaldığı ayrı şeyler"** — kendisi sordu, kimse söylemedi. Kanal ayrımı mantığını bir kademe aşağı, öğretilmemiş bir yere taşıdı. Ti/Te `data/raw-data2`'de mevcut (`src/ts_parser.py`), Hat B'de kullanılabilir. | kendi başına kullanabiliyor | Hat B başlarken Ti/Te'nin destekleyici mi taşıyıcı mı olacağına karar |
| 31 Ağu 2026 | **Veri sızıntısı ve sıçan düzeyinde bölme** | Bağımsız birim sıçan; çizgi satırların arasından değil hayvanın etrafından geçer. Birini-dışarıda-bırak: her turda bir sıçan tamamen dışarıda, kalanla öğren, onu tahmin et. Küçük test setinin yanıltıcılığını kendi cümlesiyle gerekçelendirdi. Oran seçilmez — "herkes sırayla" kuralı oranı belirler. | anlıyor | Kodda sızıntı denetimini kendi başına yapabilmesi (ölçekleme/eşik yalnız eğitim tarafından) |
| 31 Ağu 2026 | **Erken pencere gerilimi — 89. dakika problemi** | **"Tahmin etmiyorsun artık bakıyorsun, böyle olmuş böyle olacak diyorsun; bir öngörü değil"** — maç benzetmesini kendi cümlesine çevirdi. Pencere uzadıkça doğruluk artar, bilimsel değer düşer; kesme noktası fizyolojik gerekçeyle seçilir, sonuca bakarak değil. | anlıyor | Hat B'de erken pencere eşiğinin literatür + veri şekliyle birlikte belirlenmesi |

---

## Nasıl kullanılır (ajan için)

- Oturum sonunda: bu oturumda gerçekten öğretilen kavram(lar)ı ekle. Yalnızca
  Şefika kendi cümlesiyle geri anlatabildiyse "anlıyor" ya da üstü yaz.
- Oturum başında: ilgili kavram burada varsa, en baştan anlatma — "geçen sefer
  şunu konuşmuştuk, üstüne koyalım" de.
- Hedef her kavramda: bir sonraki sefer Şefika'nın o adımı kendi başına
  düşünebilmesi.
