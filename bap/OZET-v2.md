# BAP başvurusu — Özet Bilgi alanı (v2)

**Proje:** BAPSİS ID 16216 · "Uyarlanabilir Solunum Zekası: Hipoksiye Bağlı Nöral Plastisitenin Derin Öğrenme ile Modellenmesi"
**Alan:** BAPSİS → Özet Bilgi → Özet (sınır **150–250 kelime**)
**Bu sürüm:** 246 kelime · yazıldı 31 Ağustos 2026 · Şefika onayladı ve sisteme kopyaladı
**Önceki sürüm:** Nisan 2026 (220 kelime) — `archive/` altına alınmadı, yalnız BAPSİS'te ve
`~/Desktop/TEZ ÖNERİ/Basvuru_Formu_Genel.doc` içinde duruyor.

**Dayandığı kararlar:** `KARARLAR.md` K-04 (fenotip dili yok) · K-06 (kalibrasyon kısıtı beyan
edilir, mutlak hacim karşılaştırması ana iddia değil) · K-07 (ana soru kanal ayrımı) · K-08
(iddia çıktı düzeyinde).

⚠️ **Başlık hâlâ eski çerçeveyi taşıyor.** "Uyarlanabilir Solunum Zekası… Derin Öğrenme ile
Modellenmesi" ifadesi metnin yeni omurgasıyla tam örtüşmüyor. Başlık değişikliği tez öneri
onayına bağlı olduğundan **ayrı bir karar gerektirir** — Şefika danışmanıyla görüşecek.

⚠️ **Süre.** Ay dağılımı 12 aya göre kuruldu (Genel Bilgiler ekranında 12 seçili). Tez normal
bitişi 15.11.2026; harcamalar yalnız normal süre içinde yapılabiliyor. Süre danışmanla
görüşülecek, sonuca göre bu blok güncellenir.

---

## Metin

**Konu ve Literatür:** Kronik hipoksiye ventilatuvar aklimatizasyon, solunum kontrol ağlarında zamanla kurulan bir uyum sürecidir. Bu uyum çoğunlukla dakika ventilasyonunun faz ortalamaları üzerinden değerlendirilmekte; yanıtın solunum frekansı üzerinden mi tidal hacim üzerinden mi kurulduğu ayrıştırılmamaktadır. Oysa solunum ritmi ile inspiratuvar amplitüd santral solunum ağında farklı düzeneklerce belirlenir. Serotonerjik, adenozinerjik ve inflamatuvar modülasyonun bu iki bileşen üzerindeki ayrışmış etkisi nicel olarak tanımlanmamıştır.

**Özgün Değer:** Proje, tamamlanmış kronik sürekli hipoksi protokollerinden elde edilmiş pletismografi kayıtlarını kullanarak farmakolojik blokajın ventilatuvar yanıtı hangi kanaldan değiştirdiğini ayrıştırmayı amaçlamaktadır. Solunum frekansı kanalı cihaz kalibrasyon düzeltmesi görmemiştir; kanal ayrımı bu nedenle veri setinin en güvenilir katmanı üzerine kurulmaktadır. İkinci özgün yön, gaz geçişini izleyen erken solunum örüntüsünden geç dönem dakika ventilasyonunun öngörülüp öngörülemeyeceğinin, derin öğrenme ile basit referans modellerin aynı veri bölmelerinde karşılaştırılmasıyla sınanmasıdır; üstünlük gösterilemezse basit model tercih edilecektir.

**Yöntem ve Aşamalar:** Sekiz gruba dağılmış 94 sıçana ait kayıtlar kullanılacaktır. Çalışma; veri ve protokol doğrulaması (2 ay), faz geçiş dinamiğinin karma modellerle analizi ve kanal ayrımının her ajan için raporlanması (4 ay), tahmin hattının kurulması ve model karşılaştırması (4 ay), bulguların yazıma dönüştürülmesi (2 ay) olmak üzere 12 ayda tamamlanacaktır. Bölme sıçan düzeyinde yapılacak, ön işleme yalnız eğitim verisinde öğrenilecektir. Hacim kanallarındaki kalibrasyon katsayıları cihaz kaydından türetilmediğinden, birincil sonuçlar katsayılı ve katsayısız raporlanacaktır.

**Beklenen Etki:** Proje, hipoksik ventilatuvar uyumun hangi solunum bileşeni üzerinden kurulduğunu ajan bazında tanımlayan yeniden üretilebilir bir çerçeve sunacaktır. Erken solunum verisinin geç yanıt hakkında ek öngörü taşıyıp taşımadığına dair sonuç, insan çalışmalarında sınanabilecek aday göstergenin tanımlanmasına zemin hazırlayacaktır.

---

## v1'den çıkarılanlar ve gerekçeleri

| Çıkarılan | Neden |
|---|---|
| "milisaniyelik çözünürlükte fenotip tahmini" | Veri izin vermiyor; etiket sıçan başına tek ve sabit |
| "Adaptif, Stabil, Yıkıcı fenotipler" ve "biyolojik olarak doğrulanmış" | K-04: bu üçlünün hiçbir çıktıda karşılığı yok; arşivdeki gerçek küme sayısı 4-5, adları farklı |
| "Slow Feature-based LSTM" | Projede böyle bir mimari yok; ad `2023_BSPC` makalesinden alınmış |
| İlaç rollerinin "hedef etiket" olarak kullanılması | Etiket ilaç grubuysa model bilineni geri okur, yeni bilgi üretmez |
| SHAP / XAI ekseni | Sınıflandırma omurgası düştüğü için dayanağı kalmadı |
| "olası çöküş anlarını öngörebilen algoritma" | "Çöküş" fenotip kalıntısı; öngörü henüz sınanmadı |
| "yoğun bakım ventilatör algoritmaları" | `VIZYON.md` iddia sınırının içinde |
| "96 sıçan" | Veri setinde 94 var (CSH_DMSO'da 10) |

## v1'e eklenenler

- Kanal ayrımı ana soru olarak (K-07)
- Frekans kanalının kalibrasyondan etkilenmemiş olması — özgünlük iddiasının dayanağı artık bir mimari adı değil, veri gerçeği
- Kalibrasyon kısıtının açık beyanı (K-06) — v1'de hiç yoktu
- Basit modelin kazanması hâlinde tercih edileceğinin yazılması
