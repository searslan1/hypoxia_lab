# Oturum kaydı — 31 Ağustos 2026

**Konu:** Tez çerçevesinin yeniden kurulması ve BAP başvurusunun düzeltilmesi
**Süre:** ~14:20 – 17:45 · **Katılan:** Şefika + Kuzey (merkez asistan)
**Sonuç:** Çerçeve kararı verildi, karar defteri kuruldu, ekip genişletildi, BAP metninin ilk yarısı düzeltildi.

Bu dosya, repo bir ay durduktan sonra nasıl yeniden ayağa kaldırıldığını ve hangi kararların
neden verildiğini gösterir. Kararların kanonik hâli [KARARLAR.md](KARARLAR.md) dosyasındadır.

---

## 1. Nereden başladık

Repo **29 Temmuz'dan beri durgundu** (33 gün). Kongre bildirisi gönderilmiş, çalışma ağacında
bir aydır commit'lenmemiş değişiklikler kalmıştı. Şefika tez bağlamını kaybettiğini söyledi.

Oturum BAPSİS başvurusuyla açıldı ve ilk saatte şu bulundu: **Nisan 2026'da yazılmış BAP
başvuru metni, Temmuz 2026'da alınan çerçeve kararıyla çelişiyordu ve dört ay boyunca kimse
fark etmemişti.**

Metindeki savunulamaz iddialar:

| İddia | Gerçek |
|---|---|
| "milisaniyelik çözünürlükte fenotip tahmini" | Etiket sıçan başına tek ve sabit; veri izin vermiyor |
| "biyolojik olarak doğrulanmış Adaptif/Stabil/Yıkıcı fenotipler" | Bu üçlünün hiçbir çıktıda karşılığı yok; arşivdeki gerçek küme sayısı 4-5, adları farklı |
| "Slow Feature-based LSTM mimarisi" | Projede yok; ad `2023_BSPC` makalesinden alınmış |
| İlaç rollerinin "hedef etiket" olarak kullanılması | Etiket ilaç grubuysa model bilineni geri okur |
| "96 sıçan" | Veri setinde 94 var (CSH_DMSO'da 10) |
| Kalibrasyon belirsizliği | Metinde hiç geçmiyordu, oysa tüm hacim bulguları ona bağlı |

Teşhis: hiçbiri kötü niyet değildi. Metin **veriden değil, hedeften** yazılmıştı.

## 2. Çerçeve kararı — kanal ayrımı (K-07)

Şefika "durumlar tamamen fizyolojiye kaydı gibi ama nörobilimde de kalmak istiyorum" dedi.

Ortaya çıkan çözüm, fizyolojiden sapmadan nörobilime inen bir alt soru oldu:

> Dakika ventilasyonu = frekans × tidal hacim. Aynı ventilasyon artışına iki yoldan ulaşılır.
> Beyin bu ikisini ayrı yerlerden yönetir. **Hangi farmakolojik blokaj ritim kanalını, hangisi
> amplitüd kanalını değiştiriyor?**

Kararı destekleyen teknik gerçek: kalibrasyon düzeltmesi yalnız `MVb` ve `TVb`'ye uygulanmış;
**`f` ve `VCO2` hiçbir grupta düzeltilmemiş.** Yani en temiz kanal, aynı zamanda ritim
üretecine en yakın çıktı. Kısıt, yönü gösterdi.

Fizyolojik omurga (MVb geçiş dinamiği + erken→geç tahmin) korundu; kanal ayrımı destekleyici
bileşenden **taşıyıcı bulguya** terfi etti.

## 3. Kalibrasyon kapandı — olumsuz (K-06)

Danışman bildirdi: kayıt **hem bulunamayacak hem gerekli görülmüyor.** `_PI` katsayıları
kalıcı olarak türetilmiş değerler olarak kalıyor.

Bağlayıcı sonucu: **gruplar arası mutlak hacim karşılaştırması tezin ana iddiası olamaz.**
Ağırlık temiz kanallara ve grup içi zamansal dinamiğe kaydı. Bu, K-07'yi bağımsız olarak
destekledi — iki ihtiyaç aynı yerde buluştu.

Bu karar bir persona planını da öldürdü: WBP cihaz uzmanının açılma koşulu bu kayda bağlıydı (K-09).

## 4. Karar defteri kuruldu

Oturumun asıl bulgusu şuydu: **Nisan-Temmuz çelişkisi bilgi eksikliğinden değil, kararların
kayıtsızlığından doğdu.** Kararlar dağınıktı — VIZYON'da, commit mesajlarında, oturum
kayıtlarında.

[KARARLAR.md](KARARLAR.md) kuruldu. Kural: **esaslı bir karar deftere girmeden verilmiş
sayılmaz.** Karar değişirse eski kayıt silinmez, işaretlenir. Dışarı gidecek her metin
yazılmadan önce defter okunur. Repoya giren her ajanın ilk okuyacağı dosya.

17 kayıt: K-01..K-05 Temmuz'dan geriye dönük, K-06..K-17 bu oturumdan.

## 5. Ekip: 2 rolden 4'e

| Ad | Rol | Durum |
|---|---|---|
| **Usta** | Bilimsel direktör, tek orkestratör | vardı |
| **Ölçü** | Veri, istatistik, modelleme | vardı |
| **Köprü** | Solunum nörobiyolojisi, mekanizma-literatür | **açıldı** |
| **Kalem** | Bilimsel iletişim, yazım, iddia denetimi | **açıldı** |

Adları Şefika seçti ("basit ve akılda kalıcı"; dağ adları reddedildi). *Köprü*, beyin
sapındaki **pons**un Türkçesidir.

**Köprü'nün asıl işi mekanizma iddiası üretmek değil, sınırlamaktır** (K-08): "frekans yolu
etkilenmiştir" yazılabilir, "preBötC inhibe olmuştur" yazılamaz. WBP devreyi değil, devrenin
çıktısını ölçer.

**Kalem'in kuralı:** her olgusal cümle ya Ölçü'nün çıktısına, ya Köprü'nün paketine, ya
KARARLAR.md'ye, ya bir atfa izlenmeli. İzlenemiyorsa cümle yazılmaz, eksik bildirilir.

Kalem'e iki referans hazırlandı: `kurumsal-format.md` (enstitünün 12.09.2025 tarihli tez yazım
kılavuzundan ve APA-7 dokümanından çıkarıldı) ve `akademik-dil.md` (üslup, iddia derecelendirme).

Kılavuzdan çıkan, bilinmesi gereken maddeler: **zaman kipi kuraldır** (bulgular -di'li edilgen,
literatür -mişli) · Giriş+Genel Bilgiler tezin **en fazla %20-30'u** · TURNITIN benzerlik sınırı
**%30** · tez özeti **250-300 kelime**, alt başlıksız · **kullanılan yazılıma da atıf yapılır**
(Python, pandas, statsmodels, scikit-learn kaynakçaya girecek — sürümleri şimdiden kaydet).

## 6. BAP başvurusunda yapılanlar

- **Özet (K-12):** yeniden yazıldı, 246 kelime, Şefika onayladı ve sisteme kopyaladı → `bap/OZET-v2.md`
- **Proje ekibi (K-14):** Erdal Gümüş çıkarıldı — GANO şartı sağlanmıyor, iş paketleri düşmüştü, repoda kod katkısı yok, bütçede bursiyer kalemi zaten yoktu
- **Anahtar kelimeler:** makine öğrenmesi terimleri çıktı (biri K-04'ü doğrudan ihlal ediyordu: "Denetimsiz Makine Öğrenimi"), fizyoloji terimleri girdi. Ayrıca "Biyomedikal Ekipmanlar (Tıbbi Cihaz)" iki listeden çıkarıldı — proje cihaz geliştirmiyor
- **Çalışma takvimi (K-15):** altı paket baştan kuruldu → `bap/IS-PAKETLERI.md`. Eskisinde **fizyolojik analiz iş paketi hiç yoktu**; yenisinde kanal ayrımı kendi paketi (İP3)
- **Bütçe (K-16):** dokunulmadı; sarf kalemleri laboratuvarın genel ihtiyacı, bilinen risk kayda geçti

## 7. Oturumun en pahalı bulgusu (K-17)

"Başvuruyu Tamamla" ekranı **üç engel** gösterdi, üçü de Şefika'nın dışında:

1. 🔴 **Yayın şartı blokajı** — bu oturuma kadar bilinmiyordu. Yürütücünün tamamlanmış bir
   projesinden çıkması gereken yayın yapılmamış. Rapor eksiğinden ağır; süresi bilinmiyor.
2. **Süresi geçen ara/sonuç raporu** — yürütücüde, görece hızlı çözülür.
3. **Başvuru penceresi 77 gün önce doldu** — tez öneri onayı 15.12.2025 + 6 ay kuralı.
   Muhatap BAP koordinasyon birimi.

Metin ne kadar iyileştirilirse iyileştirilsin, bu üçü kalkmadan başvuru gönderilemez.

## 8. Düzeltilen yanlış varsayım

Kongre bildirisinin kabul edildiği varsayılıyordu. Sistemden okundu: bildiri **0090**, durum
**"Değerlendirildi — Son karar için bekliyor."** Kabul değil. Kongre 7-10 Ekim 2026, Malatya
(37 gün). Sistemde 3 kayıt görünüyor; diğer ikisi 🌫️ bilinmiyor.

## 9. Açık kalanlar

**Danışmana sorulacak:** süre (12 ay, tezin normal bitişi 15.11.2026'ya nasıl sığacak) · başlık
(eski çerçeveyi taşıyor, değişimi tez öneri onayına bağlı) · 🔴 **yayın şartı hangi projeden ve
ne zaman kapanıyor** — bu, BAP hattının bu dönem gerçekçi olup olmadığını belirler.

**BAP birimine sorulacak:** süre istisnası mümkün mü · kabul sonrası ekibe araştırmacı
eklenebiliyor mu (Erdal'ın kapısı) · geçmiş etkinliğin gideri karşılanabiliyor mu (kongre kalemi).

**Metinde kalan:** `Basvuru_Formu_Genel.doc` içindeki altı bölüm hâlâ eski çerçevede — Amaç ve
Gerekçe, Konu ve Kapsam, Literatür Özeti, Özgün Değer, Yöntem, Başarı Ölçütleri. Özet artık
referans metindir, diğerleri ona uydurulacak.

**Repoda kalan:** `YOL_HARITASI.md` Aşama 1'in kongre bölümü kanal ayrımına göre gözden
geçirilebilir · `src/ts_*` modülleri hâlâ import edilmiyor ve testsiz.

## 10. Bu oturumun commit'leri

| Hash | Ne |
|---|---|
| `b4778f4` | Temmuz düzeni (arşiv taşımaları rename olarak) + kanal ayrımı çerçevesi 6 dosyaya işlendi |
| `b7c80dd` | KARARLAR.md + Köprü ve Kalem + Kalem'in referansları + BAP özeti v2 |
| `dc24381` | BAP iş paketleri v2 + ekip düzeltmesi + blokaj tespiti |

Push yapılmadı. 17 test geçiyor.
