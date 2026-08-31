# Karar Defteri

Bu projedeki her **esaslı** karar buraya girer. Girmeyen karar verilmiş sayılmaz.

**Neden var:** 31 Ağustos 2026'da şu görüldü — Nisan'da yazılmış BAP başvuru metni, Temmuz'da
alınan çerçeve kararıyla çelişiyordu ve dört ay boyunca kimse fark etmemişti. Kararlar yanlış
değildi; dağınıktı. Bu defter o dağınıklığın panzehiri.

## Kullanım

- Bir karar VIZYON/YOL_HARITASI/CLAUDE.md'yi değiştiriyorsa, önce buraya yazılır.
- Her kayıt **neyi bağladığını** söyler — yani bundan sonra ne yapılamaz.
- Karar değişirse eski kayıt **silinmez**, `↩︎ K-xx ile değişti` işaretiyle bırakılır.
- Dışarı gidecek her metin (BAP, tez bölümü, bildiri, sunum) yazılmadan önce bu defter okunur.
- Ajanlar repoya girdiğinde `CLAUDE.md`'den sonra ilk bunu okur.

---

## K-01 · Analiz ham veriden başlar

**Tarih:** 29 Temmuz 2026 · **Veren:** Şefika
**Karar:** Analiz hattı `data/processed_files/` üzerinden değil, ham veriden kurulur (`src/build_from_raw.py`).
**Gerekçe:** İşlenmiş dosyalarda MVb ve TVb zaten faz-özel katsayılarla çarpılmıştı. Aynı katsayının ikinci kez uygulanması riski yapısaldı.
**Bağladığı:** Üst üste çarpma artık yapısal olarak imkânsız. `processed_files` ana analizde kullanılmaz.
**İşlendiği yer:** `src/build_from_raw.py` · `OTURUM_KAYDI_2026-07.md` §3

## K-02 · Danışmanın faz-özel kalibrasyon katsayıları uygulanır

**Tarih:** 29 Temmuz 2026 · **Veren:** Danışman (K. E. Başaran), Şefika uyguladı
**Karar:** MVb ve TVb kanallarına faz-özel düzeltme katsayıları uygulanır; yalnız arıza öncesi ölçülen gruplara (CON, DMSO, CSH_CON, CSH_DMSO, CSH_IST ilk 8).
**Gerekçe:** Filtre tıkanması ve yeniden kalibrasyon ölçüm serisini ikiye böldü. Kalibrasyon kararı PI yetkisindedir.
**Bağladığı:** `f` ve `VCO2` hiçbir grupta düzeltilmez. Veri seti temiz ve düzeltilmiş kanal olarak ikiye ayrılır.
**İşlendiği yer:** `src/build_from_raw.py:74-89` · `bildiri/KALIBRASYON_NOTU.md`
**Not:** Katsayılar cihaz kaydından değil, CSH_IST ilk8/son4 oranından **türetilmiştir**. Bkz. K-06.

## K-03 · Hiçbir hayvan dışlanmadı

**Tarih:** 29 Temmuz 2026 · **Veren:** Şefika
**Karar:** Objektif QC kuralı (`MVb ≈ f × TVb`, 0,80–1,20) uygulandı; geçen hayvanların tamamı analizde kaldı.
**Gerekçe:** Sonuca bakarak hayvan çıkarmak veri seçimidir.
**Bağladığı:** Dışlama ancak önceden yazılmış objektif gerekçeyle yapılabilir.
**İşlendiği yer:** `OTURUM_KAYDI_2026-07.md` §4

## K-04 · Fenotip, PCA ve K-Means ana hattan çıkarıldı

**Tarih:** 29 Temmuz 2026 · **Veren:** Şefika
**Karar:** Fenotip sınıflandırması, PCA, K-Means ve feature-tabanlı ANOVA `archive/2026-07-27-pre-reset/` altına alındı; tezin taşıyıcı kolonu olmayacaklar.
**Gerekçe:** Kümelerin bağımsız biyolojik dayanağı yok. Küme, bağımsız biyolojik etiket olmadan klinik fenotip sayılamaz.
**Bağladığı:** "Adaptif / Stabil / Yıkıcı" üçlüsü **hiçbir çıktıda geçmez** — arşivdeki gerçek küme sayısı 4-5'tir ve adları farklıdır. Dışarıdaki bir belge bu üçlüyü "doğrulanmış" diye anıyorsa dayanağı yoktur.
**İşlendiği yer:** `VIZYON.md` §Analitik öncelikler · `archive/README.md` · `CLAUDE.md` §Arşiv

## K-05 · Kongre bildirisi gönderildi — ⏳ sonuç henüz belli değil

**Tarih:** 31 Temmuz 2026 · **Veren:** Şefika
**Karar:** 51. Ulusal Fizyoloji Kongresi'ne, danışman çerçevesi ve kalibrasyonuyla, MVb merkezli iki bulguyla gönderildi. Kongre 7-10 Ekim 2026, Malatya.
**Künye (31 Ağu 2026'da sistemden okundu):**
- Bildiri no **0090** · gönderim **31.07.2026 14:49**
- Başlık: "Kronik Sürekli Hipoksiye Ventilatuvar Aklimatizasyon ve Farmakolojik Müdahalelerin Etkisi" / *Ventilatory Acclimatization to Chronic Sustained Hypoxia and the Effects of Pharmacological Interventions*
- 🔴 **Durum: "Değerlendirildi — Son karar için bekliyor."** Bildiri **kabul edilmiş değil**; hakem değerlendirmesi bitmiş, kurul kararı bekleniyor. Bu, 31 Ağustos oturumunda düzeltildi — daha önce "kabul edildi" varsayılmıştı, yanlıştı.
- Sistemde **3 kayıt** görünüyor; yalnız bu birinin durumu okundu. 🌫️ Diğer iki bildirinin ne olduğu bilinmiyor.
- Bildiri son kabul tarihi 15.08.2026'ydı, geçti.
**Bağladığı:** Bulgular uygulanan kalibrasyona bağlıdır ve bu yöntem bölümünde açıkça beyan edilmiştir. Tez bu bulgunun **devamıdır**, tekrarı değil.
**İşlendiği yer:** `bildiri/OZET_TR.md` · `bildiri/ABSTRACT_EN.md` · merkez `kapilar.md` KT-24

---

## K-06 · Kalibrasyon kaydı arayışı kapandı — olumsuz

**Tarih:** 31 Ağustos 2026 · **Veren:** Danışman (K. E. Başaran), Şefika'ya bildirdi
**Karar:** Cihaz kalibrasyon kaydı **bulunamayacaktır ve danışman gerekli görmemektedir.** `_PI` katsayıları kalıcı olarak türetilmiş değerler olarak kalır.
**Gerekçe:** Kayıt mevcut değil; danışman analizin bu şekilde sürdürülmesini istiyor.
**Bağladığı — üç madde:**
1. **Gruplar arası mutlak hacim karşılaştırması tezin ana iddiası olamaz.**
2. Her sonuçta hangi kanala dayanıldığı yazılır — temiz (`f`, `VCO2`) mi, düzeltilmiş (`MVb`, `TVb`) mi.
3. Düzeltilmiş kanala dayanan birincil sonuçlar katsayılı **ve** katsayısız olarak, duyarlılık analiziyle birlikte raporlanır.
**Bilinmesi gereken:** Katsayılar CSH_IST ilk8/son4 oranından türetildi; o iki alt küme arasındaki fark istatistiksel olarak anlamlı değil (p=0,116) ve farkı büyük ölçüde tek bir hayvan yaratıyor (RAT11, +%72,7). Filtre etkisi doğrusal değil.
**İşlendiği yer:** `VIZYON.md` §Kanal ayrımı · `YOL_HARITASI.md` Aşama 0 · `CLAUDE.md` · `project-context.md` §4
**Kapattığı plan:** WBP Ölçüm ve Cihaz Uzmanı personasının açılma koşulu bu kayda bağlıydı → bkz. K-09

## K-07 · Tezin ana sorusu: kanal ayrımı

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika
**Karar:** Tezin ana sorusu **hangi farmakolojik blokajın hangi solunum kanalını değiştirdiğidir** — ritim (`f`) mi, amplitüd (`TVb`) mi. `f` ve `TVb` destekleyici bileşenden **taşıyıcı bulguya** terfi etti.
**Gerekçe:** İki ihtiyaç aynı yerde buluştu. Şefika nörobilimde kalmak istiyordu; K-06 mutlak hacim karşılaştırmasını zayıflatmıştı. Frekans hem kalibrasyondan etkilenmemiş temiz kanal, hem de ritim üretecine en yakın çıktı. Kısıt, yönü gösterdi.
**Bağladığı:**
- Fizyolojik omurga (MVb geçiş dinamiği + erken→geç tahmin) **korunur**; kanal ayrımı onun yerine geçmez, bir kademe altına iner.
- Kanal ayrımı her ajan için ayrı raporlanır ve ana sonuç tablosuna girer.
- Fenotip/küme çerçeveye girmez (K-04 sürüyor).
- Tahmin tarafında da sorulur: erken frekans örüntüsü ile erken hacim örüntüsünün öngörü katkısı ayrı değerlendirilir.
**İşlendiği yer:** `VIZYON.md` §Kanal ayrımı · `YOL_HARITASI.md` Aşama 1-2 · `LSTM_ONCESI_HAZIRLIK.md` · `CLAUDE.md` · `README.md` · `project-context.md`

## K-08 · İddia sınırı: kanal ayrışması çıktı düzeyindedir

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika (Kuzey önerdi, Şefika onayladı)
**Karar:** Kanal ayrışması **çıktı düzeyinde** raporlanır, devre düzeyinde kanıt olarak sunulmaz.
**Gerekçe:** WBP devreyi değil, devrenin çıktısını ölçer. `VIZYON.md`'nin "moleküler/nöral mekanizma doğrudan kanıtlanmayacak" kuralı yürürlükte.
**Bağladığı:** "Frekans yolu etkilenmiştir" yazılabilir. **"preBötC inhibe olmuştur" yazılamaz.** Devre adları hipotez kurmak için kullanılır, sonuç beyan etmek için değil.
**İşlendiği yer:** `VIZYON.md` §İddia sınırı ve §Kanal ayrımı · `project-context.md` §3

## K-09 · WBP Ölçüm ve Cihaz Uzmanı personası düşürüldü

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika (Kuzey önerdi)
**Karar:** Planlanan WBP cihaz uzmanı personası açılmayacak. Geriye kalan iş — ölçüm sınırlarının belgelenmesi — veri/modelleme uzmanının referans dosyası olarak yaşar.
**Gerekçe:** Personanın açılma koşulu tam cihaz/kalibrasyon envanterine bağlıydı; K-06 ile o koşul kalıcı olarak sağlanamaz hale geldi. Kalan iş tek seferlik ve küçük.
**İşlendiği yer:** `team-architecture.md` §7

## K-10 · Ekip iki personayla genişletildi

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika (Kuzey önerdi)
**Karar:** İki alt uzman açılır: **Bilimsel İletişim** (BAP/tez/bildiri/makale yazımı ve iddia denetimi) ve **Solunum Nörobiyolojisi** (mekanizma-literatür sentezi ve iddia sınırlaması). Klinik translasyon ve ürün/regülasyon personaları planda bekler — koşulları henüz sağlanmadı.
**Gerekçe:** İkisinin de iş yükü tekrarlı hale geldi: yazım yükü önümüzdeki 12 ayın en büyük çıktısı, mekanizma yorumu ise K-07 ile taşıyıcı bulguya bağlandı.
**Bağladığı:** Persona sayısı burada durur. Yeni persona `team-architecture.md` §6 ölçütünden geçmeden açılmaz.
**İşlendiği yer:** `team-architecture.md` §7 · `AGENTS.md`

## K-11 · Ekibin adları

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika (birlikte seçildi)
**Karar:** Dört role kısa Türkçe ad verildi. Klasör/skill adları teknik olarak değişmez; bu adlar konuşma ve çağırma adlarıdır.

| Ad | Rol | Skill dizini |
| --- | --- | --- |
| **Usta** | Bilimsel direktör, tek orkestratör | `translational-respiratory-science-partner` |
| **Ölçü** | Veri, istatistik, modelleme | `hypoxia-data-methodologist` |
| **Köprü** | Solunum nörobiyolojisi | `respiratory-neurobiology` |
| **Kalem** | Bilimsel iletişim ve yazım | `scientific-writing` |

**Gerekçe:** Her ad işini söylüyor ve kısa — "Kalem'e yazdır", "Ölçü'ye sor" kullanılabilir olsun diye. **Köprü**, beyin sapındaki *pons*un Türkçesidir; solunum merkezleri orada bulunur.
**Bağladığı:** Merkez asistan **Kuzey**'dir (`~/sefi-life`) ve bu ekibin parçası değildir; Kuzey koordinasyon, Usta bilimsel yön sahibidir.
**İşlendiği yer:** `AGENTS.md` · `team-architecture.md` §7 · her SKILL.md frontmatter

## K-12 · BAP başvuru özeti yeni çerçeveye taşındı

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika (onayladı ve BAPSİS'e kopyaladı)
**Karar:** BAPSİS 16216'nın Özet alanı yeniden yazıldı (246 kelime, sınır 150-250). Ana soru kanal ayrımı; fenotip/SHAP/"milisaniyelik çözünürlük"/"Slow Feature-based LSTM" ifadeleri çıkarıldı; n 96'dan 94'e düzeltildi; kalibrasyon kısıtı ilk kez metne girdi.
**Gerekçe:** Nisan 2026 metni K-04, K-06 ve K-07 ile çelişiyordu. Ayrıntılı çıkarma gerekçeleri `bap/OZET-v2.md`.
**Bağladığı:** Başvurunun geri kalan bölümleri (Amaç/Gerekçe, Konu-Kapsam, Literatür, Özgün Değer, Yöntem, Başarı Ölçütleri, Bursiyer görevleri) **hâlâ eski çerçevede** ve aynı denetimden geçmeli. Özet artık referans metindir; diğer bölümler ona uydurulur.
**Açık kalan iki şey:**
- 🌫️ **Başlık** hâlâ eski çerçeveyi taşıyor ("Uyarlanabilir Solunum Zekası…"). Değişikliği tez öneri onayına bağlı; danışmanla görüşülecek.
- 🌫️ **Süre.** Ay dağılımı 12 aya kuruldu; tez normal bitişi 15.11.2026. Danışmanla görüşülecek.
**İşlendiği yer:** `bap/OZET-v2.md` · BAPSİS 16216 Özet alanı

## K-13 · BAP başvuru penceresi geçmiş — açık risk

**Tarih:** 31 Ağustos 2026 tespiti · **Veren:** — (henüz karar yok, tespit)
**Durum:** Tez öneri onayı 15.12.2025; BAPSİS kuralı "en geç 6 ay içinde başvuru" → pencere **15.06.2026'da doldu**, ölçüm günü itibarıyla **77 gün geçmiş**. Taslak 28.04'te pencere içinde açılmış, 22.07 güncellemesi zaten dışarıda kalmış. Ayrıca yürütücünün süresi geçmiş ara/sonuç raporu tüm işlemleri bloke ettiği için gönderim de kapalı.
**Neden burada:** Metni düzeltmek bu sorunu çözmez. İkisi paralel yürür.
**Sıradaki adım:** Şefika danışmanıyla süre konusunu görüşecek. Kurtarma yolu (süre istisnası veya yeni öneri onay tarihi) **BAP birimine** sorulmalı — muhatap danışman değil, koordinasyon birimi.
**İşlendiği yer:** merkez `sefi-life/kapilar.md` KT-22 · `isler/yerli.md` A-06

## K-14 · Proje ekibi: Erdal Gümüş çıkarıldı

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika (Erdal ile konuştuktan sonra)
**Karar:** BAPSİS 16216 proje ekibinden lisans öğrencisi Erdal Gümüş çıkarılır. Ekip: yürütücü Dr. Öğr. Üyesi Kemal Erdem Başaran + araştırmacı Şefika Arslan.
**Gerekçe — dört ayrı yerden aynı sonuç:**
1. **Kural:** Lisans öğrencisi için gereken GANO şartı (2,00 ve üzeri) sağlanmıyor. Şefika Erdal'a sordu ve teyit etti. Yani ekleme zaten mümkün değildi.
2. **Çerçeve:** Ona yazılmış beş iş paketinin çoğu K-04/K-07/K-12 ile düştü — Sample Entropy ve Irregularity Score (fenotip omurgasıyla), SHAP/XAI (tamamen), LSTM merkezî rolü (artık basit modellerle yarışan bir aday).
3. **Fiili durum:** Repoda beş commit'in beşi de Şefika'nın; `src/` ve `tests/` klasörlerine dokunan dört commit'in dördü de. Erdal'ın kod katkısı yok.
4. **Beklenti:** Şefika'nın beklentisi fiilî yürütme değil, fikir alışverişiydi; kendi beyanıyla o da gerçekleşmedi (iş yükü yüksek).
**Maliyet:** Yok. Bütçeye bursiyer kalemi hiç eklenmemişti.
**Bağladığı:** Başvuru metnindeki **"Bursiyerin proje kapsamında yapacağı görevler"** bölümü tümüyle düşer. Eklere lisans öğrencisi belgesi yüklenmeyecek.
**Kaydedilen ilke:** Doğrulanmamış bir şartı sağlanmış gibi beyan edip danışmana imzalatmak gündeme gelmedi — Şefika bunu baştan reddetti.
**🌫️ Sorulacak:** BAP'ta proje kabul edildikten sonra ekibe araştırmacı eklenebiliyor mu? Eklenebiliyorsa bu karar geri döndürülebilir; ileride fiilî katkı olursa yeniden değerlendirilir. Muhatap BAP koordinasyon birimi (süre sorusuyla birlikte sorulacak).
**İşlendiği yer:** BAPSİS 16216 → Proje Ekibi · `bap/OZET-v2.md` (bursiyer bölümü notu)

## K-15 · Çalışma takvimi yeniden kuruldu

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika
**Karar:** BAP iş paketleri baştan tanımlandı. Kaynak belge **repoda** (`bap/IS-PAKETLERI.md`); BAPSİS ekranı onun türevidir, tersi değil.
**Gerekçe:** v1'in altı paketinden ikisi tümüyle düştü (biyodinamik öznitelikler → K-04; XAI → K-12), biri omurga olmaktan çıktı (LSTM → K-07). Daha önemlisi: **v1'de fizyolojik analiz iş paketi hiç yoktu** — altı paketin altısı da veri işleme ve modelleme üzerineydi.
**Yeni yapı (12 ay):** İP1 veri/protokol/zaman ekseni · İP2 faz geçiş dinamiği (karma modeller) · **İP3 kanal ayrımı — taşıyıcı bulgu** · İP4 tahmin hedefi ve referans modeller · İP5 LSTM ve model karşılaştırması · İP6 duyarlılık ve sentez.
**Bağladığı:** Paketler `bap/OZET-v2.md`'deki dört aşamayla birebir eşleşir (2 / 4 / 4 / 2 ay). Özet değişirse paketler, paketler değişirse özet güncellenir — ikisi ayrışamaz.
**Katkı yüzdeleri:** Şefika %70-85, yürütücü %15-30 aralığında; Erdal'ın eski payları yeniden dağıtıldı (K-14). Yüzdeler danışman onayına açık.
**İşlendiği yer:** `bap/IS-PAKETLERI.md` · BAPSİS 16216 → Çalışma Takvimi

## K-16 · Bütçe: sarf kalemlerine dokunulmuyor, kongre kalemi muhtemelen düşecek

**Tarih:** 31 Ağustos 2026 · **Veren:** Şefika
**Karar:** Bütçedeki dört moleküler biyoloji sarf kalemi (RNA izolasyon reaktifi, PrimePCR SYBR Green assay ×4, SYBR Green kit, cDNA sentez kiti; toplam 101.988 TL, bütçenin %68'i) **olduğu gibi bırakılır.** Bunlar Şefika'nın talebi değildir; laboratuvarın genel malzeme ihtiyacı olarak, malzeme alımından sorumlu kişi tarafından proforma faturalarıyla eklenmiştir.
**Bilinen risk (Kuzey bildirdi, Şefika değerlendirdi ve kapattı):** Bu kalemlerin proje kapsamında karşılığı yok — çalışma retrospektif veri analizidir, etik kurul "gereksiz" seçilidir, iş paketlerinde moleküler analiz adımı bulunmamaktadır. Hakem "bu kitler hangi iş paketinde kullanılıyor" diye sorabilir. Nisan formundaki "Bütçe Kalemleri Gerekçesi" bölümünde de yalnızca seyahat gerekçelendirilmiştir.
**Neden kapatıldı:** Kalemler laboratuvarın işleyişine ait; karar Şefika'nın tek başına vereceği bir konu değil. Sorulursa cevap budur.
**Kongre kalemi (48.000 TL · 51. Ulusal Fizyoloji Kongresi, Malatya, 4 gün):** Kongre 7-10 Ekim 2026. Başvuru henüz gönderilemedi (yürütücü blokajı + pencere K-13). Kalemin kongreye yetişmeyeceği kabul edildi; kalem şimdilik silinmiyor, BAP birimine sorulacak.
**Sayılar:** Kalem toplamı 149.988 TL · standart limit 150.000 TL · araştırma merkezi üzerinden talep edilebilir limit 187.500 TL.
**İşlendiği yer:** BAPSİS 16216 → Proje Bütçesi

## K-17 · Başvurunun önünde ÜÇ engel var, üçü de Şefika'nın dışında

**Tarih:** 31 Ağustos 2026 · **Kaynak:** BAPSİS "Başvuruyu Tamamla" ekranı, Şefika'nın görüntüsü
**Tespit — sistem iki ayrı hata veriyor, üçüncüsü ayrıca biliniyor:**

1. 🔴 **Yayın şartı blokajı** *(bugün ortaya çıktı, daha önce bilinmiyordu)*: "Yayın şartı sağlanmayan projeniz bulunduğundan proje başvurusu ve harcama süreçleri sistem tarafından bloke edilmiştir." Yürütücünün tamamlanmış bir projesinden çıkması gereken yayın yapılmamış. **Bu, rapor eksiğinden ağır bir engel** — yayın süreci ay/yıl alabilir. Ne kadar sürede kalkacağı 🌫️ bilinmiyor.
2. **Süresi geçen ara/sonuç raporu** *(30 Ağu'dan beri biliniyor)*: yürütücü raporu yükleyince kalkar; görece hızlı çözülebilir.
3. **Başvuru penceresi geçmiş** (K-13): 15.06.2026'da doldu, 77 gün geçti. Muhatap BAP koordinasyon birimi.

**Bağladığı:** Metin ne kadar iyileştirilirse iyileştirilsin, bu üç engel kalkmadan başvuru gönderilemez. Üçü de Şefika'nın elinde değil: ilk ikisi yürütücüde, üçüncüsü BAP biriminde.
**Bunun tez çalışmasına etkisi yok.** BAP metni için yapılan çerçeve düzeltmeleri (K-12, K-15) aynı zamanda tezin altyapısıdır ve başvurudan bağımsız olarak geçerlidir.
**Sıradaki soru — danışmana:** Yayın şartı hangi projeden kaynaklanıyor ve ne zaman kapanması bekleniyor? Cevap, BAP hattının bu dönem gerçekçi olup olmadığını belirler.
**İşlendiği yer:** merkez `sefi-life/isler/yerli.md` A-06 · `kapilar.md` KS-06
