# Hipoksi Lab — Kapsamlı Analiz Raporu

**Tarih:** Nisan 2025  
**Proje:** Kronik Sürekli Hipoksi (CSH) Modelinde İlaç Etkilerinin Ventilatuvar Yanıt Üzerindeki Analizi

---

## 1. Çalışmanın Amacı

Bu çalışma, sıçanlarda 1 haftalık kronik sürekli hipoksi (CSH) maruziyetinden sonra gelişen **Ventilatuvar Aklimatizasyon (VAH)** oluşumunun farklı ilaç müdahaleleriyle nasıl etkilendiğini araştırmaktadır. İlaçlar iki mekanizmik eksende seçilmiştir:

- **Plastisite ekseni:** Serotonin ve adenozin yolakları üzerinden nöronal güçlenme mekanizmalarını hedefler
  - **Ketanserin (KET):** 5-HT2A reseptör antagonisti (Gq yolağı)
  - **SB-269970 (SB):** 5-HT7 reseptör antagonisti (Gs yolağı)
  - **Istradefylline (IST):** Adenozin A2A reseptör antagonisti
- **İnflamasyon ekseni:** Nöroinflamatuar süreçleri hedefler
  - **İbuprofen (IBU):** COX-2 inhibitörü (PGE2, IL-1β, NF-κB baskılama)

---

## 2. Deney Grupları ve Protokoller

### 2.1 Gruplar (8 grup × 12 sıçan = 96 denek)

| # | Grup | Protokol | Mekanizma Ekseni | Açıklama |
|---|------|----------|------------------|----------|
| 1 | CON | Akut | Kontrol | Normoksik kontrol |
| 2 | DMSO | Akut | Kontrol | Çözücü kontrolü |
| 3 | CSH_CON | Kronik | Kontrol | CSH + araç kontrolü |
| 4 | CSH_DMSO | Kronik | Kontrol | CSH + DMSO |
| 5 | CSH_IST | Kronik | Plastisite | CSH + Istradefylline |
| 6 | CSH_SB | Kronik | Plastisite | CSH + SB-269970 |
| 7 | CSH_KET | Kronik | Plastisite | CSH + Ketanserin |
| 8 | CSH_IBU | Kronik | İnflamasyon | CSH + İbuprofen |

### 2.2 Protokol Farkı

Akut ve kronik gruplar **farklı deney protokollerine** tabidir — bu ayrım analiz açısından kritiktir:

**Akut protokol (CON, DMSO):** Hayvanlar normoksik ortamda başlar.
- Baseline = Normoksi (dinlenme ölçümü)
- HVR = Hipoksi (akut hipoksik yanıt)
- Post-HVR = Normoksi (hipoksi sonrası toparlanma)

**Kronik protokol (tüm CSH grupları):** Hayvanlar 1 hafta hipokside tutulduktan sonra ölçüm alınır.
- Baseline = Hipoksi (1 haftanın ardından hayvanın "yeni normali")
- Pre-CHVR = Normoksi (normoksiye çekilince ventilasyon hala yüksek mi? → VAH kanıtı)
- CHVR = Hipoksi (kronik hipoksik yanıt)

> **Önemli:** Kronik gruplarda "baseline" hipoksi altında ölçülür, bu nedenle akut ve kronik grupların baseline değerleri doğrudan karşılaştırılmamalıdır.

### 2.3 Ölçülen Parametreler

| Parametre | Birim | Açıklama |
|-----------|-------|----------|
| f | nefes/dk | Solunum frekansı |
| TVb | mL | Tidal hacim (bir nefeste alınan hava miktarı) |
| MVb | mL/dk | Dakika ventilasyonu (f × TVb = toplam hava akışı) |
| VCO2 | mL/dk | CO₂ üretimi (metabolik gösterge) |

---

## 3. Protokol İspatı: Grup-İçi One-Way ANOVA

### 3.1 One-Way ANOVA Nedir?

One-Way ANOVA (Tek Yönlü Varyans Analizi), **bir bağımsız değişkenin** (faktörün) **üç veya daha fazla düzeyinin** bir bağımlı değişken üzerinde anlamlı fark yaratıp yaratmadığını test eden istatistiksel bir yöntemdir.

Temel mantığı şudur: Ölçülen değerlerdeki toplam varyansı iki parçaya böler:
- **Gruplar arası varyans:** Farklı grupların (düzeylerin) ortalamaları arasındaki farklılıktan kaynaklanan varyans
- **Grup içi varyans:** Aynı gruptaki bireylerin kendi aralarındaki doğal dağılım

Bu ikisinin oranı **F istatistiği** olarak hesaplanır. F değeri ne kadar büyükse, gruplar arası fark, grup içi dalgalanmaya kıyasla o kadar belirgindir.

### 3.2 Burada Nasıl Kullandık?

Amacımız: "Bir gruptaki hayvanların ölçüm değerleri, deney fazları arasında gerçekten değişiyor mu?" sorusuna cevap bulmak. Bu, protokolün çalıştığının kanıtıdır — eğer hayvan hipoksiye girdiğinde ventilasyonu değişmiyorsa, deney başarısızdır.

**Model:** `MVb ~ C(Faz)` — yani bağımlı değişken MVb (dakika ventilasyonu), bağımsız faktör ise Faz (baseline / HVR / post-HVR). Her grup ve parametre için ayrı ayrı test uygulandı.

**Somut örnek — CON grubunda MVb:**

CON grubundaki 12 sıçanın MVb değerleri üç fazda ölçülmüş:

```
           Baseline     HVR (Hipoksi)   Post-HVR
CON_RAT1     912          1734            1299
CON_RAT2     870          1471            1137
CON_RAT3    1086          1821            1198
...          ...           ...             ...
Ortalama    1103          2160            1529
```

ANOVA şunu sorar: "Bu üç sütundaki farklılıklar, sıçanların doğal bireysel varyasyonlarıyla açıklanabilir mi, yoksa fazlar arasında gerçek bir fark var mı?"

Sonuç: **F=30.21, p=3.50×10⁻⁸** — bu, fazlar arasındaki farkın şansla açıklanamayacak kadar büyük olduğunu gösterir. CON grubundaki sıçanlar hipoksiye maruz kaldığında ventilasyonlarını 912→1734 mL/dk gibi neredeyse iki katına çıkarmaktadır. Protokol çalışmaktadır.

### 3.3 Grafik Referansları

Bu bölümün sonuçları aşağıdaki grafiklerde görselleştirilmiştir:

- **`figures/anova_protocol_heatmap.png`** — Tüm grup × parametre kombinasyonları için faz etkisi anlamlılığını gösteren ısı haritası. Hücrelerdeki değer = -log₁₀(p), yıldız (★) = p < 0.05. Koyu renkler daha güçlü anlamlılığı ifade eder. Bu tek grafikte tüm protokol ispatı sonuçlarını karşılaştırmalı olarak görebilirsiniz.
- **`figures/protocol_bars_MVb.png`** — Her grubun MVb değerlerinin faz bazlı bar grafiği (SD hata barları). Baseline → HVR/normoksi → post/hipoksi geçişlerindeki ventilasyon değişimini gözle görülür hale getirir.
- **`figures/protocol_bars_f.png`**, **`figures/protocol_bars_TVb.png`**, **`figures/protocol_bars_VCO2.png`** — Diğer parametrelerin aynı formattaki grafikleri.

### 3.3 Akut Gruplar Sonuçları

| Grup | f | TVb | MVb | VCO2 |
|------|---|-----|-----|------|
| **CON** | p=0.012 * | p<0.001 *** | p<0.001 *** | p=0.088 |
| **DMSO** | p=0.788 | p<0.001 *** | p<0.001 *** | p=0.002 ** |

**Yorum:**

- Her iki akut grupta da TVb ve MVb parametrelerinde fazlar arası çok güçlü anlamlı farklar mevcut. Hayvanlar hipoksiye maruz kaldığında ventilasyonlarını belirgin biçimde artırmış, deney başarıyla çalışmıştır.
- CON grubunda frekans da anlamlı değişiyor (p=0.012): hayvanlar hem daha hızlı hem daha derin nefes alarak yanıt veriyor.
- DMSO grubunda frekans değişmiyor (p=0.788): bu gruptaki ventilasyon artışı tamamen tidal hacim artışı üzerinden gerçekleşiyor. Bu, DMSO'nun solunum frekansı kontrolünü etkileyebileceğine dair bir ipucu olabilir.

### 3.4 Kronik Gruplar Sonuçları

| Grup | f | TVb | MVb | VCO2 |
|------|---|-----|-----|------|
| **CSH_CON** | p=0.789 | p=0.123 | **p=0.061** | p=0.207 |
| **CSH_DMSO** | p=0.857 | p=0.017 * | p<0.001 *** | p=0.734 |
| **CSH_IST** | p=0.509 | p=0.368 | **p=0.073** | p=0.017 * |
| **CSH_SB** | p=0.006 ** | p<0.001 *** | p<0.001 *** | p=0.103 |
| **CSH_KET** | p=0.004 ** | p<0.001 *** | p<0.001 *** | p<0.001 *** |
| **CSH_IBU** | p=0.033 * | p=0.004 ** | p<0.001 *** | p<0.001 *** |

**Yorum:**

- **CSH_CON:** Hiçbir parametrede anlamlı faz farkı yok (MVb sınırda, p=0.061). Bu çok önemli bir bulgudur. Hayvan 1 hafta hipokside kalmış, sonra normoksiye çekilmiş, tekrar hipoksiye alınmış — ve ventilasyonu neredeyse aynı kalmış. Bu, sistemin bir "denge durumuna" (aklimatizasyon) ulaştığını gösterir. Baseline zaten hipokside ölçülüyor, normoksiye geçince ventilasyon biraz yükseliyor, tekrar hipoksiye dönünce eski seviyeye iniyor — toplam değişim istatistiksel olarak anlamsız.

- **CSH_IST (Istradefylline):** MVb sınırda (p=0.073). Adenozin A2A blokajı altındaki hayvanlar da CSH_CON'a benzer bir stabilite gösteriyor — fazlar arası keskin değişim yok. Bu, IST'nin VAH'ı bozmadığını düşündürüyor.

- **CSH_KET ve CSH_SB:** Tüm parametrelerde güçlü anlamlı farklar. Bu ilaçlar altında hayvanlar faz geçişlerinde çok belirgin ventilasyon değişimleri yaşıyor. Serotonin blokajı, "aklimatize" olmuş sistemi bozmuş ve fazlar arasındaki denge ortadan kalkmıştır.

- **CSH_IBU:** Tüm parametrelerde anlamlı. İnflamasyon baskılanması da solunum dinamiklerini güçlü biçimde değiştiriyor.

---

## 4. Two-Way ANOVA: Grup × Zaman İnteraksiyonu

### 4.1 Two-Way ANOVA Nedir?

One-Way ANOVA tek bir faktörün etkisini test ederken, **Two-Way ANOVA iki faktörün hem ayrı ayrı hem birlikte** etkisini test eder. Üç ayrı soru sorar:

1. **Faktör A'nın ana etkisi:** Tüm zaman noktaları göz ardı edildiğinde, gruplar arasında anlamlı fark var mı?
2. **Faktör B'nin ana etkisi:** Tüm gruplar göz ardı edildiğinde, zaman noktaları arasında anlamlı fark var mı?
3. **İnteraksiyon (A × B):** Bir faktörün etkisi, diğer faktörün düzeyine göre değişiyor mu?

İnteraksiyon kavramını somutlaştıralım: Diyelim ki iki ilaç grubumuz var ve üç zaman noktamız. Her iki grupta da zaman geçtikçe değer artıyor olabilir (ana zaman etkisi). Ama eğer bir grupta artış dik, diğerinde yataysa, bu "interaksiyon" demektir — ilacın etkisi zamana bağlı olarak değişmektedir.

Grafik olarak düşünürsek: her grubun zaman-değer çizgisi paralel gidiyorsa interaksiyon yoktur. Çizgiler birbirini kesiyorsa veya farklı eğimlere sahipse, interaksiyon vardır.

### 4.2 Burada Nasıl Kullandık?

**Model:** `MVb ~ C(Grup) * C(Faz)` — iki faktör: Grup (hangi ilaç) ve Faz (baseline / normoksi / hipoksi). Yıldız (*) operatörü hem ana etkileri hem interaksiyonu modele dahil eder.

Akut ve kronik protokolleri **ayrı ayrı** analiz ettik çünkü fazların fizyolojik anlamları farklıdır (akutta "HVR" = hipoksi, kronikte "pre-CHVR" = normoksi).

**Somut örnek — Kronik protokolde MVb:**

Altı kronik grubun (CSH_CON, CSH_DMSO, CSH_IST, CSH_SB, CSH_KET, CSH_IBU) MVb değerlerini üç fazda (baseline/normoksi/hipoksi) inceledik:

```
               Baseline(hipoksi)  Normoksi(pre-CHVR)  Hipoksi(CHVR)
CSH_CON            ~1450              ~1735               ~1580
CSH_IST            ~1350              ~1640               ~1390
CSH_KET            ~1550              ~1280               ~1080
CSH_SB             ~1400              ~1100               ~1020
CSH_IBU            ~1250              ~1050               ~1000
CSH_DMSO           ~1450              ~1850               ~1550
```

Üç soruya cevap:
- **Grup ana etkisi (F=37.77, p<0.001):** Evet, grupların genel ortalamaları farklı. Bazı ilaç grupları ortalamada daha düşük ventilasyon gösteriyor.
- **Faz ana etkisi (F=5.98, p=0.003):** Evet, faz geçişleri ventilasyonu değiştiriyor.
- **İnteraksiyon (F=9.43, p=1.14×10⁻¹²):** **Evet, çok güçlü.** Farklı ilaç grupları faz geçişlerine farklı şekilde tepki veriyor.

Bu interaksiyonun anlamı şudur: CSH_CON ve CSH_IST normoksiye çekildiğinde ventilasyonları yükselirken (VAH kanıtı), CSH_KET, CSH_SB ve CSH_IBU'da normoksiye çekildiğinde ventilasyon düşüyor veya artmıyor. Çizgiler paralel gitmiyor — kesişiyor. İlaçlar, hayvanların zaman noktalarına verdiği tepkiyi değiştiriyor.

### 4.3 Grafik Referansları

Bu bölümün sonuçları **interaksiyon çizgi grafiklerinde** görselleştirilmiştir:

- **`figures/twoway_interaction_chronic_MVb.png`** — Kronik protokolde MVb'nin Grup × Faz interaksiyon grafiği. Her çizgi bir ilaç grubunu temsil eder. Çizgilerin birbirini kesmesi veya farklı eğimlere sahip olması, interaksiyon olduğunun görsel kanıtıdır. Özellikle CSH_CON/CSH_DMSO çizgilerinin normokside yukarı çıkarken, CSH_KET/SB/IBU çizgilerinin aşağı inmesi dikkat çekicidir.
- **`figures/twoway_interaction_chronic_TVb.png`** — TVb interaksiyonu. Tidal hacim stratejisindeki ilaç farklılıkları burada belirgindir.
- **`figures/twoway_interaction_chronic_f.png`** — Frekans interaksiyonu. Çizgilerin daha paralel seyretmesi, frekans kontrolünün ilaçlardan nispeten bağımsız olduğunu doğrular (p=0.220).
- **`figures/twoway_interaction_chronic_VCO2.png`** — VCO2 metabolik yanıt interaksiyonu.
- **`figures/twoway_interaction_acute_MVb.png`** — Akut protokolde CON vs DMSO karşılaştırması. Paralel çizgiler, DMSO'nun zamana bağlı yanıtı değiştirmediğini gösterir (interaksiyon p=0.630).
- **`figures/twoway_interaction_acute_*.png`** — Diğer akut parametre grafikleri (f, TVb, VCO2).

### 4.3 Akut Protokol Sonuçları (CON vs DMSO)

| Parametre | Grup Etkisi | Zaman Etkisi | **İnteraksiyon** |
|-----------|-------------|--------------|-------------------|
| f | F=0.06, p=0.804 | F=3.41, p=0.039 * | F=1.43, **p=0.247** |
| TVb | F=0.34, p=0.561 | F=45.11, p<0.001 *** | F=0.65, **p=0.523** |
| MVb | F=1.74, p=0.192 | F=72.17, p<0.001 *** | F=0.46, **p=0.630** |
| VCO2 | F=2.29, p=0.135 | F=5.21, p=0.008 ** | F=1.38, **p=0.258** |

**Yorum:** Hiçbir parametrede anlamlı interaksiyon yok. Bunu grafik olarak düşünürsek: CON ve DMSO'nun zaman-değer çizgileri neredeyse paralel gidiyor. Her iki grupta da hipokside ventilasyon artıyor, post'ta düşüyor — aynı paternde. DMSO, hayvanların zamana bağlı yanıtını değiştirmiyor. Bu, DMSO'nun güvenli bir araç kontrol olduğunu doğrular.

Zaman etkisi ise çok güçlü: TVb'de F=45.11, MVb'de F=72.17. Her iki gruptaki hayvanlar da hipoksiye girdiğinde ventilasyonlarını dramatik biçimde artırıyor.

### 4.4 Kronik Protokol Sonuçları (6 CSH Grubu)

| Parametre | Grup Etkisi | Zaman Etkisi | **İnteraksiyon** |
|-----------|-------------|--------------|-------------------|
| f | F=10.22, p<0.001 *** | F=6.26, p=0.002 ** | F=1.32, **p=0.220** |
| TVb | F=19.53, p<0.001 *** | F=0.16, p=0.848 | F=2.02, **p=0.033 *** |
| MVb | F=37.77, p<0.001 *** | F=5.98, p=0.003 ** | F=9.43, **p=1.14×10⁻¹² *** |
| VCO2 | F=2.44, p=0.036 * | F=6.87, p=0.001 ** | F=1.89, **p=0.049 *** |

**Yorum — Bu tablodaki en kritik bulgu MVb interaksiyonudur (p=1.14×10⁻¹²):**

- **MVb interaksiyonu:** İlaç gruplarının ventilasyon yanıtı zamana bağlı olarak anlamlı biçimde farklılaşıyor. CSH_CON normoksiye geçtiğinde ventilasyon yükselirken (VAH kanıtı), CSH_KET/SB/IBU'da bu yükselme olmuyor veya düşüş yaşanıyor. İlaçlar, hayvanların faz geçişlerine tepkisini temelden değiştiriyor. Bu, ilaçların VAH oluşumunu **farklı şekillerde** etkilediğinin doğrudan istatistiksel kanıtıdır.

- **TVb interaksiyonu (p=0.033):** Tidal hacim yanıtı da ilaçlara göre farklılaşıyor. Bazı ilaçlar (KET, SB, IBU) hacim stratejisini baskılarken, CSH_CON ve CSH_IST hacim stratejisini koruyor.

- **VCO2 interaksiyonu (p=0.049):** Sınırda anlamlı. Metabolik yanıtlar da ilaçtan etkileniyor — özellikle KET ve IBU gruplarında VCO2'nin faz geçişlerindeki paterni diğer gruplardan ayrılıyor.

- **f interaksiyonu (p=0.220):** Anlamlı değil. Bu, solunum frekansının faz geçişlerindeki paterninin tüm ilaç gruplarında benzer olduğunu gösterir. Frekans kontrolü, kullanılan ilaçlardan nispeten bağımsız görünmektedir — ilaçların ana etkisi hacim ve toplam ventilasyon üzerindedir.

---
## Neden Bu Sıralama?
1. Post-hoc testleri doğru yönlendirmek için:
Post-hoc testleri (Tukey HSD, pairwise karşılaştırmalar) hangi değişkenlerde yapacağınızı bilmeniz gerekir. Ham verilerle (VT, f, VE ayrı ayrı) post-hoc yapmak yerine, fizyolojik olarak anlamlı bileşik metrikler (VT/f oranı, VE değişim yüzdesi gibi) oluşturup bunlar üzerinde post-hoc yapmak daha bilgilendiricidir.

2. Çoklu karşılaştırma problemini azaltmak için:
Ham değişkenlerin her biri üzerinde ayrı ayrı post-hoc yapmak, test sayısını gereksiz artırır ve Tip I hata riskini yükseltir. Türetilmiş öznitelikler, birden fazla ham değişkeni tek bir anlamlı metrikte birleştirerek test sayısını azaltır.

3. Fizyolojik yorumlanabilirlik:
Seçiminizde de görüldüğü gibi — f interaksiyonu anlamsız çıkmış (p=0.220), ama VT ve VE üzerinde anlamlı etkiler var. Türetilmiş bir öznitelik olan VT/f oranı, solunum paternindeki kompansatuar mekanizmayı (frekans sabitken hacim değişimi) doğrudan yakalayan bir metrik. Bu, post-hoc'ta "hangi ilaç grupları arasında solunum stratejisi farklı?" sorusuna daha net cevap verir.

## 5. Türetilmiş Öznitelikler ve Gruplar Arası One-Way ANOVA

### 5.1 Öznitelik Mühendisliği Nedir ve Neden Yaptık?

Ham veriler (f, TVb, MVb, VCO2) doğrudan fizyolojik bir soru yanıtlamaz. Örneğin, bir sıçanın baseline MVb'si 1000 ve HVR MVb'si 2000 ise, yanıt büyüklüğü 1000 mL/dk'dır. Başka bir sıçanın baseline'ı 500, HVR'si 1500 ise, yanıt yine 1000 mL/dk'dır — ama oran olarak birincisi 2 kat, ikincisi 3 kat artırmıştır. Her iki bilgi de farklı bir hikaye anlatır.

Bu yüzden ham değerlerden **türetilmiş öznitelikler** (derived features) hesapladık. Her biri belirli bir fizyolojik soruyu yanıtlar:

| Öznitelik | Formül | Fizyolojik Soru |
|-----------|--------|-----------------|
| **MVb_Response** | MVb_yanıt − MVb_baseline | "Hayvan hipoksiye ne kadar güçlü yanıt verdi?" (mL/dk cinsinden mutlak fark) |
| **Central_Plasticity** | MVb_yanıt / MVb_baseline | "Yanıt oransal olarak ne büyüklükte?" (>1 = artış, <1 = azalma) |
| **Frequency_Ratio** | f_yanıt / f_baseline | "Hayvan nefes hızını ne kadar artırdı?" |
| **Volume_Ratio** | TVb_yanıt / TVb_baseline | "Hayvan nefes derinliğini ne kadar artırdı?" |
| **Strategy_Bias** | Frequency_Ratio / Volume_Ratio | "Yanıtı frekans mı yoksa hacim üzerinden mi veriyor?" (>1 = hız-baskın, <1 = derinlik-baskın) |
| **Metabolic_Cost** | VCO2_yanıt / VCO2_baseline | "Metabolik maliyet ne kadar arttı?" |
| **Ventilation_Efficiency** | MVb_yanıt / VCO2_yanıt | "Birim CO₂ üretimi başına ne kadar hava hareket ettiriyor?" |
| **Post_Response** | MVb_post − MVb_baseline | Akut: "Hipoksi sonrası ventilasyon baseline'a döndü mü?" / Kronik: "Normokside ventilasyon hala yüksek mi? (VAH kanıtı)" |
| **Plasticity_Persistence** | MVb_post / MVb_yanıt | "Yanıtın ne kadarı kalıcı?" |
| **VAH_Evidence** | MVb_normoksi / MVb_baseline | Sadece kronik: "Normoksiye çekilince ventilasyon baseline'ın kaç katı?" (>1 = VAH var) |

> **Protokol duyarlılığı:** Bu öznitelikler akut ve kronik gruplar için farklı hesaplanır. Akut gruplarda "yanıt" = HVR (hipoksi), kronik gruplarda "yanıt" = hypoxia_response (CHVR). Kronik gruplarda "post" = normoxia_response (pre-CHVR). Bu ayrım, eski pipeline'daki karışıklığın düzeltilmesiyle mümkün olmuştur.

### 5.2 Grafik Referansları

Her özniteliğin grup bazlı dağılımı iki farklı grafik setiyle görselleştirilmiştir:

- **`figures/boxplot_Feature_Central_Plasticity.png`** — Santral plastisite endeksinin grup bazlı boxplot'u. CON grubunun yüksek değerleri ile CSH_KET/SB/IBU'nun düşük değerleri arasındaki dramatik fark net biçimde görülür.
- **`figures/boxplot_Feature_MVb_Response.png`** — MVb yanıt büyüklüğü dağılımı. Akut grupların (CON, DMSO) yüksek pozitif değerleri ile kronik grupların sıfıra yakın veya negatif değerleri karşılaştırmalı.
- **`figures/boxplot_Feature_Strategy_Bias.png`** — Strateji önyargısı dağılımı.
- **`figures/drug_comparison_Feature_Central_Plasticity.png`** — Aynı verinin SEM hata barlı bar grafiği formatı. İlaç karşılaştırması için daha uygun format.
- **`figures/drug_comparison_Feature_*.png`** — Tüm 10 öznitelik için SEM hata barlı ilaç karşılaştırma grafikleri.
- **`figures/correlation_heatmap.png`** — Öznitelikler arası korelasyon matrisi. Hangi özniteliklerin birbirleriyle güçlü ilişkili olduğunu gösterir.
- **`figures/summary_panel.png`** — Dört ana özniteliğin (MVb_Response, Central_Plasticity, Strategy_Bias, Plasticity_Persistence) tek panelde özet görünümü.

### 5.2 One-Way ANOVA ile Gruplar Arası Karşılaştırma

Bölüm 3'teki ANOVA'dan farkı: orada **aynı grup içindeki farklı zaman noktalarını** karşılaştırdık (protokol ispatı). Burada ise **farklı grupların aynı öznitelikteki değerlerini** karşılaştırıyoruz.

**Model:** `Feature ~ C(Group)` — bağımlı değişken türetilmiş öznitelik, bağımsız faktör ise Grup (8 düzey).

**Somut örnek — Central_Plasticity:**

```
Grup        Ortalama    SD      Anlam
CON         1.89        0.14    Hipokside ventilasyon 1.89 kat artıyor
DMSO        1.66        0.08    Biraz düşük ama yine kuvvetli artış
CSH_CON     1.08        0.15    Neredeyse artış yok — aklimatize olmuş
CSH_IST     1.13        0.08    CSH_CON'a benzer
CSH_KET     0.96        0.06    Hipokside ventilasyon düşmüş bile
CSH_SB      0.97        0.10    Neredeyse aynı
CSH_IBU     0.96        0.09    En düşük plastisite
CSH_DMSO    1.15        0.09    CSH kontrollerine yakın
```

ANOVA bu 8 grubun ortalamalarının aynı popülasyondan gelip gelemeyeceğini test eder. Sonuç: **F=92.26, p=9.24×10⁻³⁸** — gruplar arasındaki fark inanılmaz derecede güçlüdür. CON grubunun 1.89'luk ortalamasıyla CSH_IBU'nun 0.96'lık ortalaması arasındaki fark, rastlantıyla açıklanamaz.

### 5.3 Tüm Özniteliklerin ANOVA Sonuçları

| Öznitelik | F | p | Yorum |
|-----------|---|---|-------|
| **Central_Plasticity** | 92.26 | 9.24×10⁻³⁸ | *** En anlamlı öznitelik |
| **MVb_Response** | 79.68 | 2.45×10⁻³⁵ | *** En güçlü grup farkı |
| **Volume_Ratio** | 56.61 | 6.76×10⁻³⁰ | *** Güçlü |
| **VAH_Evidence** | 40.42 | 8.14×10⁻¹⁹ | *** (sadece kronik gruplar) |
| **Post_Response** | 35.50 | 4.76×10⁻²³ | *** |
| **Plasticity_Persistence** | 34.92 | 8.07×10⁻²³ | *** |
| **Strategy_Bias** | 24.49 | 3.42×10⁻¹⁸ | *** |
| **Frequency_Ratio** | 3.12 | 0.005 | ** |
| **Metabolic_Cost** | 2.11 | 0.051 | Sınırda |
| **Ventilation_Efficiency** | 0.23 | 0.977 | Anlamsız |

### 5.4 Ne Öğrendik?

**En güçlü ayrışma** Central_Plasticity (F=92.26) ve MVb_Response'dadır (F=79.68). Kronik hipoksi maruziyeti santral plastisite endeksini ve toplam ventilasyon yanıtını dramatik biçimde düşürmektedir.

**VAH_Evidence (F=40.42):** Sadece kronik gruplarda hesaplanan bu öznitelik, ilaçların VAH oluşumunu farklı ölçülerde baskıladığını doğrular. CSH_CON'da oran ~1.58 (normokside ventilasyon baseline'dan %58 yüksek → VAH var) iken, CSH_KET'te ~0.69 (normokside ventilasyon düşmüş → VAH yok).

**Ventilation_Efficiency anlamsız (p=0.977):** MVb/VCO2 oranı gruplar arasında farklılaşmıyor. İlaçlar ventilasyonu baskılasa da metabolik verimliliği bozmamaktadır — bu, ilaçların toksite yaratmadığına dair dolaylı bir güvence işareti.

---

## 6. Post-Hoc Karşılaştırmalar

### 6.1 Post-Hoc Test Nedir ve Neden Gerekli?

ANOVA bize "gruplar arasında en az bir yerde anlamlı fark var" der, ama **hangi** gruplar arasında olduğunu söylemez. 8 grubumuz olduğunda 8×7/2 = 28 olası çift karşılaştırma vardır. Her birini ayrı ayrı t-testi ile test etseydik, çoklu karşılaştırma problemi (multiple comparisons problem) ortaya çıkardı: 28 test yaparsak, sırf şans eseri bazılarında "anlamlı" sonuç bulma olasılığı çok yükselir.

Post-hoc testler, bu problemi p-değerlerini düzelterek (adjust ederek) çözer. Üç farklı yöntem kullandık:

**Tukey HSD (Honestly Significant Difference):** Tüm çift karşılaştırmalar için özel olarak tasarlanmış bir yöntem. Orta düzeyde muhafazakardır. Birincil sonuçlarımızı bu yöntemle raporladık.

**Bonferroni düzeltmesi:** En muhafazakar yöntem. Her p-değerini toplam karşılaştırma sayısıyla çarpar. Yanlış pozitif riski en düşüktür ama gerçek farkları kaçırma riski de en yüksektir. Hocanın tercih ettiği yöntemdir — "emin olduğumuz sonuçlar" için bu kullanılır.

**Fisher's LSD (Least Significant Difference):** En liberal yöntem. Düzeltme yapmaz, sadece ANOVA anlamlı çıktıysa t-testi uygular. Sınırda sonuçları keşfetmek için yedekte tutulur.

### 6.2 Somut Örnek — MVb_Response Tukey HSD

CON grubunun ortalama MVb yanıtı 982.6 mL/dk. Her CSH grubuyla karşılaştırdığımızda:

```
Karşılaştırma               Fark (mL/dk)    p (düzeltilmiş)    Anlamlı?
CON vs CSH_CON              −871.5          <0.001              Evet
CON vs CSH_DMSO             −794.9          <0.001              Evet
CON vs CSH_IST              −845.1          <0.001              Evet
CON vs CSH_KET              −999.9          <0.001              Evet
CON vs CSH_SB               −1031.7         <0.001              Evet
CON vs CSH_IBU              −1031.3         <0.001              Evet
CON vs DMSO                 −144.8           0.389              Hayır
```

Bu, "CON vs DMSO hariç tüm karşılaştırmalar anlamlıdır" demektir. CON vs DMSO'nun anlamsız olması beklenen sonuçtur — DMSO araç kontrolüdür.

Daha ilginç karşılaştırmalar CSH gruplarının kendi aralarındadır:

```
CSH_DMSO vs CSH_IBU         −236.3          0.010               Evet
CSH_DMSO vs CSH_KET         −204.9          0.042               Evet
CSH_DMSO vs CSH_SB          −236.7          0.010               Evet
CSH_DMSO vs CSH_IST          +50.1          0.998               Hayır
```

Bu şunu gösterir: **IBU, KET ve SB, kronik hipoksi tek başına yaptığının ötesinde ek baskılama yaratmaktadır** (CSH_DMSO'dan bile düşük). Ama **IST**, CSH_DMSO'dan farklı değildir — adenozin blokajı ek bir baskılama yaratmıyor.

### 6.3 Tüm Özniteliklerdeki Tukey HSD Özeti

| Öznitelik | Anlamlı Çift Sayısı | En Belirgin Bulgular |
|-----------|---------------------|----------------------|
| **Central_Plasticity** | 17/28 | CON→tüm CSH'ler düşüş. CSH_DMSO→CSH_IBU/KET/SB da anlamlı |
| **MVb_Response** | 15/28 | Yukarıdaki örnekte açıklandı |
| **Post_Response** | 15/28 | CSH_KET/SB/IBU çok düşük; CSH_CON/IST korunmuş |
| **Volume_Ratio** | 13/28 | Tüm CSH'lerde hacim artışı baskılanmış |
| **Strategy_Bias** | 12/28 | Tüm CSH'ler frekans-baskın stratejiye kaymış |
| **VAH_Evidence** | 9/15* | IBU/KET/SB baskılanmış; IST korunmuş |
| **Plasticity_Persistence** | 15/28 | KET/SB/IBU'da en düşük kalıcılık |
| **Frequency_Ratio** | 1/28 | Sadece CON vs CSH_IST anlamlı |
| **Metabolic_Cost** | 1/28 | Sadece CSH_CON vs CSH_IST |
| **Ventilation_Efficiency** | 0/28 | Hiçbir çift anlamlı değil |

*VAH_Evidence sadece 6 kronik grupta hesaplandığından maksimum 15 çift.

### 6.4 Bonferroni vs Tukey Karşılaştırması

Bonferroni daha muhafazakar olduğu için, Tukey'de sınırda anlamlı çıkan bazı karşılaştırmalar (örn. CSH_DMSO vs CSH_KET, Tukey p=0.039) Bonferroni'de anlamsız kalabilmektedir. Güçlü sonuçlar (p<0.001) her iki yöntemde de korunur. Hocanın Bonferroni tercihiyle tutarlı olarak, sadece Bonferroni'de de anlamlı çıkan sonuçları kesin kabul etmekteyiz.

---

## 7. GLMM — Genelleştirilmiş Doğrusal Karma Etkili Model

### 7.1 GLMM Nedir?

GLMM (Generalized Linear Mixed Model), ANOVA'dan daha gelişmiş bir istatistiksel modeldir. ANOVA'nın iki sınırlamasını aşar:

**Birincisi — bireysel farklılıklar:** Normal ANOVA, her sıçanı bağımsız bir gözlem olarak ele alır. Ama aynı sıçandan gelen farklı ölçümler birbirine bağlıdır — 500 gram ağırlığındaki bir sıçanın tüm değerleri, 300 gramlık bir sıçandan sistematik olarak farklı olabilir. GLMM bu bireysel farklılıkları "rastgele etki" (random effect) olarak modele dahil eder.

**İkincisi — etki büyüklüğü:** ANOVA sadece "fark var mı / yok mu" sorusuna cevap verir (F ve p değerleri). GLMM ise her grubun referans gruba göre **ne kadar** farklı olduğunu katsayı (β) olarak verir. Bu katsayılar doğrudan yorumlanabilir.

### 7.2 Burada Nasıl Kullandık?

**Model:** `Feature ~ C(Group) + (1|Subject)`

Bu formülün parçaları:
- `Feature`: bağımlı değişken (örn. MVb_Response)
- `C(Group)`: sabit etki — her grubun referans gruba göre farkı (β katsayıları)
- `(1|Subject)`: rastgele etki — her sıçanın bireysel sapması (rastgele intercept)

Referans grup: CON (alfabetik sırayla ilk). Diğer grupların katsayıları, CON'a göre farkı ifade eder.

### 7.3 Grafik Referansları

GLMM sonuçları **forest plot** (orman grafiği) formatında görselleştirilmiştir:

- **`figures/glmm_forest_Feature_MVb_Response.png`** — MVb yanıtı için β katsayıları ve 95% güven aralıkları. Her çizgi bir ilaç grubunu temsil eder. Kırmızı noktalar = anlamlı (p < 0.05), gri = anlamsız. Sıfır çizgisinden uzaklık, CON grubuna göre farkın büyüklüğünü gösterir.
- **`figures/glmm_forest_Feature_VAH_Evidence.png`** — VAH kanıtı katsayıları. CSH_KET, CSH_SB ve CSH_IBU'nun negatif yönde güçlü sapması açıkça görülür.
- **`figures/glmm_forest_Feature_Strategy_Bias.png`** — Strateji önyargısı katsayıları. Tüm CSH gruplarının pozitif yönde sapması (frekans-baskın kayma) net biçimde izlenir.
- **`figures/glmm_forest_Feature_Central_Plasticity.png`**, **`figures/glmm_forest_Feature_*.png`** — Diğer tüm öznitelikler için forest plot'lar.

### 7.3 Somut Örnek — MVb_Response

```
Parametre         β (katsayı)    Standart Hata    z         p
─────────────────────────────────────────────────────────────
Intercept (CON)    982.6          48.2           20.39     <0.001
CSH_CON           −871.5          62.1          −14.03     <0.001
CSH_DMSO          −794.9          62.1          −12.80     <0.001
CSH_IST           −845.1          62.1          −13.61     <0.001
CSH_KET           −999.9          62.1          −16.10     <0.001
CSH_SB           −1031.7          62.1          −16.61     <0.001
CSH_IBU          −1031.3          62.1          −16.61     <0.001
DMSO              −144.8          62.1           −2.33      0.011
─────────────────────────────────────────────────────────────
Group_Var         12,540          (rastgele etki varyansı)
```

**Nasıl okunur:**

- **Intercept = 982.6:** CON grubunun ortalama MVb yanıtı 982.6 mL/dk.
- **CSH_KET = −999.9:** KET grubunun yanıtı, CON'dan 999.9 mL/dk daha düşük. Yani KET grubunun ortalama yanıtı: 982.6 − 999.9 = **−17.3 mL/dk** (negatif! Hipokside ventilasyon baseline'dan bile düşmüş).
- **DMSO = −144.8, p=0.011:** DMSO'nun CON'dan 144.8 mL/dk farkı istatistiksel olarak anlamlı ama küçük.
- **Group_Var = 12,540:** Bireysel sıçanlar arasındaki varyans. Bu değerin büyüklüğü, aynı grup içindeki sıçanların bile birbirinden oldukça farklı yanıtlar verebildiğini gösterir. Bu yüzden GLMM (bireysel farkları hesaba katan) ANOVA'dan (hesaba katmayan) daha güvenilir sonuçlar üretir.

### 7.4 VAH_Evidence Modeli (Yalnızca Kronik Gruplar)

| Parametre | β | p | Yorum |
|-----------|---|---|-------|
| Intercept (CSH_CON) | **1.181** | — | CSH_CON'da normoksi/baseline = 1.18 → normokside ventilasyon %18 yüksek (VAH var) |
| CSH_DMSO | +0.092 | 0.030 | DMSO hafif artırıcı |
| CSH_IBU | **−0.464** | <0.001 | İbuprofen: 1.181 − 0.464 = **0.72** → normokside ventilasyon düşüyor (VAH yok!) |
| CSH_KET | **−0.495** | <0.001 | Ketanserin: 1.181 − 0.495 = **0.69** → en güçlü VAH baskılayıcı |
| CSH_SB | **−0.444** | <0.001 | SB: 1.181 − 0.444 = **0.74** → güçlü baskılayıcı |
| CSH_IST | ≈0 | >0.05 | **IST'de VAH korunmuş** (CSH_CON'dan fark yok) |

**Bu tablo çalışmanın ana çıktılarından biridir:**

- **CSH_KET, CSH_SB, CSH_IBU** gruplarında VAH kanıtı anlamlı biçimde düşük. Bu ilaçlar, serotonin yolaklarını (KET: 5-HT2A, SB: 5-HT7) veya inflamatuar yolağı (IBU: COX-2) bloke ederek aklimatizasyonu baskılamıştır.

- **CSH_IST** grubunda VAH korunmuş. Adenozin A2A blokajı, serotonin veya inflamasyon yolakları kadar kritik bir hedef değildir.

### 7.5 Strategy_Bias Modeli

- Tüm CSH grupları CON'a kıyasla daha yüksek strateji önyargısı (β: +0.49 ile +0.70 arası). Kronik hipokside hayvanlar frekans-baskın (hızlı ve sığ) stratejiye kayıyor.
- En yüksek önyargı: CSH_IBU (β=+0.70) ve CSH_SB (β=+0.70). Bu ilaçlar hacim yanıtını neredeyse tamamen ortadan kaldırıyor, hayvanları sadece hızlı-sığ nefes almaya zorluyor.

**Grafik referansları:**
- **`figures/strategy_bias_mechanisms.png`** — Strategy Bias'ın mekanizma ekseni bazlı (Kontrol / Plastisite / İnflamasyon) violin + strip plot'u (sol panel) ve tüm grupların detaylı boxplot'u (sağ panel). Sol panelde mekanizma eksenlerinin belirgin ayrışması, sağ panelde ise bireysel grup farklılıkları görülür.
- **`figures/glmm_forest_Feature_Strategy_Bias.png`** — GLMM β katsayılarının forest plot'u. Tüm CSH gruplarının pozitif yöndeki kayması net biçimde izlenir.

---

## 8. K-Means Kümeleme — Fenotip Analizi

### 8.1 K-Means Kümeleme Nedir?

K-Means, **denetimsiz öğrenme** (unsupervised learning) yöntemidir. Buraya kadarki tüm analizlerde (ANOVA, GLMM) biz grupları önceden biliyorduk (CON, CSH_KET vs.) ve "bu gruplar arasında fark var mı?" diye sorduk. K-Means ise tam tersini yapar: **grup etiketlerini görmezden gelir** ve yalnızca öznitelik değerlerine bakarak sıçanları benzer profillere (kümeler = fenotiplere) ayırır.

Çalışma prensibi:
1. k adet rastgele merkez noktası (centroid) seç
2. Her sıçanı en yakın merkeze ata
3. Merkezleri, atanan sıçanların ortalaması olarak güncelle
4. 2-3 adımlarını tekrarla (yakınsayana kadar)

**Elbow metodu** ile optimal k'yı belirliyoruz: k=2'den k=10'a kadar deneyip, inertia (küme içi toplam mesafe) eğrisinin "dirsek" yaptığı noktayı seçiyoruz. Bizde k=4 çıktı.

### 8.2 Grafik Referansları

- **`figures/elbow_curve.png`** — Elbow (dirsek) eğrisi: k sayısına karşı inertia grafiği. k=4'te dirsek noktası, kırmızı çizgiyle işaretli.
- **`figures/clustering_pca.png`** — K-Means sonuçlarının PCA üzerinde dağılımı. Her renk bir fenotipi temsil eder. Fenotiplerin PCA uzayında ne kadar ayrıştığını gösterir.
- **`figures/group_phenotype_heatmap.png`** — Grup × Fenotip yoğunluk ısı haritası. Hangi ilaç grubunun hangi fenotipte yoğunlaştığını sayısal olarak gösterir.
- **`figures/pca_groups.png`** — PCA scatter plot, grup renklendirmeli. 8 grubun öznitelik uzayındaki konumlarını gösterir.
- **`figures/pca_mechanisms.png`** — PCA scatter plot, mekanizma ekseni renklendirmeli (Kontrol=yeşil, Plastisite=kırmızı, İnflamasyon=mavi). Mekanizmik ayrışmanın PCA üzerindeki yansıması.

### 8.2 Burada Nasıl Kullandık?

5 öznitelik kullandık: MVb_Response, Central_Plasticity, Strategy_Bias, Frequency_Ratio, Volume_Ratio. Önce StandardScaler ile tüm öznitelikleri aynı ölçeğe getirdik (ortalaması 0, standart sapması 1), sonra K-Means uyguladık.

**Amaç:** "İlaç gruplarından bağımsız olarak, sıçanlar kaç farklı solunum profiline (fenotipe) ayrılıyor? Ve hangi ilaç grupları hangi fenotiplerde yoğunlaşıyor?" sorusuna yanıt bulmak.

### 8.3 Fenotip Dağılımları (%)

| Grup | Fenotip 0 | Fenotip 1 | Fenotip 2 | Fenotip 3 |
|------|-----------|-----------|-----------|-----------|
| **CON** | 0 | 33.3 | 0 | **66.7** |
| **DMSO** | 0 | **75.0** | 0 | 25.0 |
| CSH_CON | **83.3** | 0 | 16.7 | 0 |
| CSH_DMSO | **66.7** | 0 | 33.3 | 0 |
| CSH_IST | **66.7** | 0 | 33.3 | 0 |
| CSH_KET | **75.0** | 0 | 25.0 | 0 |
| CSH_IBU | **58.3** | 0 | 41.7 | 0 |
| CSH_SB | 41.7 | 0 | **58.3** | 0 |

### 8.4 Fenotip Yorumları

**Fenotip 3 — "Sağlıklı Yanıt":** CON grubunun baskın fenotipi (%66.7). Yüksek MVb yanıtı, yüksek plastisite, dengeli solunum stratejisi. Normal hipoksik yanıtı temsil eder.

**Fenotip 1 — "Hafif Baskılanmış Yanıt":** DMSO grubunun baskın fenotipi (%75). CON'a yakın ama biraz düşük yanıt. DMSO'nun hafif baskılayıcı etkisini yansıtıyor olabilir.

**Fenotip 0 — "Kronik Hipoksi Profili":** Tüm CSH gruplarının birincil fenotipi. Düşük MVb yanıtı, düşük plastisite, frekans-ağırlıklı strateji. Kronik hipoksi maruziyetinin yarattığı temel solunum profilini temsil eder.

**Fenotip 2 — "Şiddetli Baskılanma":** CSH_SB'de en yoğun (%58.3), CSH_IBU'da da belirgin (%41.7). Fenotip 0'dan bile daha düşük yanıt profili. Bu ilaçların solunum kontrol mekanizmalarını en ağır biçimde baskıladığını gösterir.

### 8.5 Neden Bu Önemli?

K-Means'in gücü, grup etiketlerinden bağımsız çalışmasıdır. Algoritma CON veya CSH_KET'in ne olduğunu bilmez — sadece sayısal profillere bakar. Ve yine de:

- CON ve DMSO'yu tamamen ayrı fenotipler (3 ve 1) olarak tanımlamıştır
- Tüm CSH gruplarını Fenotip 0 veya 2'ye yerleştirmiştir
- Fenotip 1 ve 3'e hiçbir CSH sıçanı atamamıştır

Bu, kronik hipoksinin yarattığı fizyolojik değişimin, bireysel öznitelik farklarından bile tespit edilecek kadar belirgin olduğunu gösterir. Ayrıca CSH_SB'nin %58.3'ünün en şiddetli fenotipe (2) düşmesi, SB-269970'in solunum profilini en radikal biçimde değiştiren ilaç olduğunu destekler.

---

## 9. Mekanizmik Sentez

### 9.1 Plastisite Ekseni

| İlaç | Hedef | VAH Baskılama | MVb Baskılama | Strateji Etkisi |
|------|-------|---------------|---------------|-----------------|
| **KET** (5-HT2A antag.) | Gq yolağı | **Çok güçlü** (−0.49) | Çok güçlü (−1000) | Yüksek önyargı |
| **SB** (5-HT7 antag.) | Gs yolağı | **Güçlü** (−0.44) | Çok güçlü (−1032) | En yüksek önyargı |
| **IST** (A2A antag.) | Adenozin | **Yok** (korunmuş) | Güçlü (−845) | Orta önyargı |

**Çıkarım:** Serotonin yolakları (hem Gq hem Gs), VAH oluşumunda adenozin yolağından çok daha kritiktir. KET ve SB hem VAH'ı hem ventilasyon yanıtını baskılarken, IST sadece akut yanıtı düşürüyor ama aklimatizasyonu (VAH) koruyor. Bu, serotonin-bağımlı nöroplastisitenin VAH'ın temel mekanizması olduğunu güçlü biçimde destekler.

### 9.2 İnflamasyon Ekseni

**IBU (COX-2 inhib.):** VAH baskılaması serotonin antagonistlerine yakın düzeyde (−0.46). Bu, pro-inflamatuar faktörlerin (PGE2, IL-1β) de VAH oluşumunda kritik rol oynadığını gösterir. İnflamasyon baskılanınca VAH da baskılanıyor — toplantıda sorulan "İnflamasyon baskılanırsa VAH da baskılanır mı?" sorusuna yanıt **EVET**'tir.

### 9.3 Genel Hiyerarşi (VAH Baskılama Gücü)

```
CSH_KET ≈ CSH_SB > CSH_IBU >> CSH_IST ≈ (etki yok)
  5-HT      5-HT     COX-2       A2A
```

---

## 10. Sonuç ve İleriye Dönük Öneriler

1. **VAH oluşumu** hem serotonerjik nöroplastisite hem nöroinflamasyon yolaklarına bağlıdır. Her iki eksenin de bloke edilmesi VAH'ı baskılamaktadır.

2. **Adenozin A2A yolağı** VAH oluşumu için zorunlu görünmemektedir — IST bu çalışmada VAH'ı korumayı başaran tek ilaçtır.

3. **Solunum stratejisi** kronik hipokside frekans-baskın hale geliyor; özellikle SB ve IBU altında hacim stratejisi neredeyse tamamen kayboluyor.

4. **Two-Way ANOVA interaksiyonu** (p=1.14×10⁻¹²), ilaçların zamana bağlı etkilerini istatistiksel olarak doğrulamış olup, bu çalışmanın en güçlü bulgusudur.

5. **İleriye dönük:** Bireysel hayvan analizleri (body weight, chest wall compliance vb.) ile fenotip geçişlerinin individual prediktörleri incelenebilir. Bu veriler, klinik ortamda "kişiselleştirilmiş hipoksi yönetimi" için öngörücü modellerin temelini oluşturabilir.

---

## 11. Çıktı Dosyaları Referansı

| Dosya | İçerik |
|-------|--------|
| `dataset.csv` | Düzeltilmiş ham veri (Protocol, Mechanism_Axis sütunları dahil) |
| `dataset_long.csv` | Repeated measures formatı (long format) |
| `features.csv` | 10 türetilmiş öznitelik |
| `protocol_validation_anova.csv` | Protokol ispatı — 32 grup-içi test |
| `twoway_anova_acute.csv` | Two-Way ANOVA — akut protokol |
| `twoway_anova_chronic.csv` | Two-Way ANOVA — kronik protokol |
| `anova_Feature_*.csv` | One-Way ANOVA (Feature ~ Group) |
| `tukey_Feature_*.csv` | Tukey HSD post-hoc |
| `bonferroni_Feature_*.csv` | Bonferroni post-hoc |
| `glmm_Feature_*.csv` | Karma etkili model sonuçları |
| `group_phenotype_table.csv` | K-Means kümeleme — sayılar |
| `group_phenotype_density.csv` | K-Means kümeleme — yoğunluklar |
| `figures/` | Tüm görsel çıktılar (aşağıda detay) |

### 11.1 Grafik Dosyaları Detayı

| Grafik | Açıklama | İlgili Rapor Bölümü |
|--------|----------|---------------------|
| `anova_protocol_heatmap.png` | One-Way ANOVA faz etkisi ısı haritası (Grup × Parametre) | Bölüm 3 |
| `protocol_bars_{param}.png` | Faz bazlı bar grafikleri, SD hata barları (f, TVb, MVb, VCO2) | Bölüm 3 |
| `twoway_interaction_{protocol}_{param}.png` | Two-Way ANOVA interaksiyon çizgi grafikleri (8 adet) | Bölüm 4 |
| `boxplot_Feature_*.png` | Öznitelik bazlı grup boxplot'ları (10 adet) | Bölüm 5 |
| `drug_comparison_Feature_*.png` | İlaç karşılaştırma bar grafikleri, SEM hata barları (10 adet) | Bölüm 5 |
| `correlation_heatmap.png` | Öznitelik korelasyon matrisi | Bölüm 5 |
| `summary_panel.png` | 4 ana özniteliğin özet paneli | Bölüm 5 |
| `glmm_forest_Feature_*.png` | GLMM β katsayı forest plot'ları (10 adet) | Bölüm 7 |
| `strategy_bias_mechanisms.png` | Strateji analizi — mekanizma ekseni + grup detay | Bölüm 7.5 |
| `elbow_curve.png` | K-Means elbow eğrisi | Bölüm 8 |
| `clustering_pca.png` | K-Means kümeleme PCA dağılımı | Bölüm 8 |
| `group_phenotype_heatmap.png` | Grup × Fenotip yoğunluk ısı haritası | Bölüm 8 |
| `pca_groups.png` | PCA — grup renklendirmeli | Bölüm 8 |
| `pca_mechanisms.png` | PCA — mekanizma ekseni renklendirmeli | Bölüm 8 |
