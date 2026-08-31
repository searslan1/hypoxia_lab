# Bildiri bulguları — danışman çerçevesi (Seçenek 2)

**Sürüm:** 28 Temmuz 2026, v4 (grup/faz bazlı kalibrasyon)
**Veri:** `data/processed_files/` → `outputs/dataset_long.csv`
**Kod:** [src/vah_analysis.py](../src/vah_analysis.py) · [src/calibration.py](../src/calibration.py) · çalıştırıcı [run_vah_analysis.py](../run_vah_analysis.py)
**Çıktılar:** `outputs/vah_*.csv`, `outputs/calibration_report.csv`

---

## ⚠️ Kalibrasyon durumu

Danışman bildirimi (28 Temmuz 2026). Önceki tek katsayı (2,416) **geri alınmıştır**.

| Grup | MVb | TVb | Not |
|---|---|---|---|
| CON, DMSO (akut) | ×2,238 | ×2,167 | tüm fazlar |
| CSH-CON, CSH-DMSO | ×2,238 | ×2,167 | tüm fazlar |
| **CSH-IST ilk 8 hayvan** | baseline 2,238 · **nHVR 3,230** · hHVR 2,534 | baseline 2,167 · **nHVR 2,570** · hHVR 2,265 | **faz-özel** |
| CSH-IST kalan 4 hayvan | — | — | düzeltme yok |
| **CSH-SB, CSH-KET, CSH-IBU** | — | — | **düzeltme yok** |

### Bunun analize etkisi

| Karşılaştırma türü | Durum | Gerekçe |
|---|---|---|
| **Akut ↔ kronik kontrol** (Katman 1) | ✅ **Güvenli** | İkisi de ×2,238; aynı ölçek |
| **Grup içi faz değişimi** (Katman 3) | ✅ **Güvenli** (IST hariç) | Düz katsayı oranı değiştirmez |
| **İlaç ↔ kontrol mutlak düzey** (Katman 2) | ❌ **KULLANILAMAZ** | CSH-CON ×2,238, ilaç grupları ham → farklı ölçek |
| **CSH-IST grup içi** | ⚠️ **Şüpheli** | nHVR katsayısı baseline'ın 1,44 katı → artışın bir kısmı katsayıdan |

**Katman 2 bildiriden çıkarılmıştır.** CSH-CON düzeltilip CSH-SB/KET/IBU düzeltilmediği için etki büyüklükleri yapay olarak g = −5,8 … −6,1 seviyesine çıkmakta; bu değerler fizyolojik olarak yorumlanamaz.

Faz eşlemesi için bkz. [PROTOKOL.md](PROTOKOL.md).

---

## Analiz çerçevesi

Danışman görüşmesindeki mantık uygulanmıştır:

> VAH kanıtı = akut kontrol grubu ile kronik grubun **eşleşen gaz koşullarında** karşılaştırılması. Baseline'lar gruplar arası karşılaştırmada kullanılmaz (akut baseline %21, kronik baseline %10 — eşdeğer değil).

**Eşleşen çiftler:**

| Akut faz | Kronik faz | Gaz |
|---|---|---|
| Post-akut HVR | Pre-CHVR | %21 O₂ |
| Akut HVR | CHVR | %10 O₂ |

Akut ve kronik hayvanlar **farklı sıçanlardır** → bağımsız örneklem (Welch t-testi, Hedges' g). Grup içi faz değişimi ise aynı hayvanın tekrarı → karma model.

Danışmanın kararı gereği **akut DMSO grubu analiz dışıdır**.

---

## KATMAN 1 — VAH kanıtı (akut kontrol ↔ kronik kontrol)

| Parametre | Koşul | Akut | Kronik | Fark | %95 GA | g | p (Holm) |
|---|---|---|---|---|---|---|---|
| **MVb** | **%21 O₂** | 3075,8 | **3882,2** | **+806,4** | 235,6 – 1377,1 | **1,16** | **0,008** |
| MVb | %10 O₂ | 4666,8 | 3573,9 | −1092,9 | −1735,2 – −450,6 | −1,42 | 0,005 |
| f | %21 O₂ | 146,6 | 153,2 | +6,6 | −9,8 – 23,0 | 0,33 | 0,412 |
| f | %10 O₂ | 123,2 | 146,9 | +23,7 | 6,4 – 40,9 | 1,12 | 0,019 |
| **TVb** | **%21 O₂** | 21,68 | **25,77** | **+4,08** | 0,08 – 8,09 | **0,84** | **0,046** |
| TVb | %10 O₂ | 38,98 | 24,97 | −14,02 | −21,08 – −6,96 | −1,69 | 0,002 |
| VCO2 | %21 O₂ | 3,32 | 2,29 | −1,03 | −2,09 – 0,02 | −0,82 | 0,110 |
| VCO2 | %10 O₂ | 2,44 | 1,89 | −0,56 | −1,42 – 0,32 | −0,52 | 0,199 |

> Akut ve kronik kontrolün ikisi de aynı katsayılarla düzeltildiği için **etki büyüklükleri ve p değerleri kalibrasyon öncesiyle aynıdır** (g=1,16; p=0,008). Yalnızca mutlak sayılar ölçeklenmiştir.

### Yorum

**Normoksik koşulda (%21 O₂) kronik hayvanlar akut hayvanlardan belirgin yüksek ventilasyon göstermektedir** (+%26, g=1,16, p=0,008). Bu, VAH'ın klasik tanımıdır: yüksek irtifadan deniz seviyesine inen organizmada ventilasyonun artmış kalması. Tidal hacim de aynı yönde (p=0,046).

**Hipoksik koşulda (%10 O₂) kronik hayvanlar daha düşük.** Akut hayvan hipoksiyle ilk kez karşılaşıp güçlü bir akut HVR üretirken (MVb 5038), kronik hayvan bu uyarana adapte olmuş durumdadır (3858). Fizyolojik olarak beklenen bir örüntüdür; **VAH'ın yokluğu anlamına gelmez.**

VCO2'de hiçbir koşulda anlamlı fark yoktur → aradaki ventilasyon farkı metabolik değildir.

---

## KATMAN 2 — İlaç ↔ kontrol mutlak düzey ❌ BİLDİRİDEN ÇIKARILDI

**Bu katman kalibrasyon durumu nedeniyle kullanılamaz.**

### Neden

CSH-CON ×2,238 ile düzeltilmiş; CSH-SB, CSH-KET ve CSH-IBU ham ölçekte. Farklı ölçekteki gruplar karşılaştırıldığında fark yapay olarak büyüyor:

| Grup | Kalibre | Ortalama | Fark | g | p (Holm) |
|---|---|---|---|---|---|
| CSH-CON (ref) | ×2,238 | 3882,2 | — | — | — |
| CSH-DMSO | ×2,238 | 3643,2 | −239,0 | −0,45 | 0,53 ns |
| CSH-IST | ×2,238–3,230 | 3330,4 | −551,8 | −0,44 | 0,53 ns |
| CSH-SB | **yok** | 1045,6 | −2836,6 | **−5,83** | <0,001 |
| CSH-KET | **yok** | 906,9 | −2975,3 | **−6,00** | <0,001 |
| CSH-IBU | **yok** | 817,8 | −3064,4 | **−6,08** | <0,001 |

Örnek — CSH-SB farkının ayrıştırılması:

```
Ham fark (kalibrasyon öncesi):   1735 − 1046 =   689
Kontrolün ölçeklenmesi:          3882 − 1735 =  2147
─────────────────────────────────────────────────────
Görünen fark:                                   2837   ← %76'sı ölçekten
```

**g = −5,8 … −6,1** değerleri fizyolojik olarak yorumlanamaz; bunlar ölçek farkının ürünüdür.

Ayrıca CSH-IST ve CSH-DMSO düzeltildikleri için kontrolle aynı ölçeğe gelmiş ve **anlamsız çıkmışlardır** (p=0,53) — kalibrasyon öncesi CSH-IST p=0,006 ile anlamlıydı.

### Çözülmesi gereken

CSH-SB, CSH-KET ve CSH-IBU için kalibrasyon katsayısı belirlenmelidir. Aynı deneyde, aynı cihazda ölçülen gruplar farklı ölçekte olamaz. Bkz. [DANISMAN_SORULARI.md](DANISMAN_SORULARI.md) B0.

---

## KATMAN 3 — Yanıtın yönü (her grup kendi baseline'ına göre)

Bu katman, körelmenin **derecesini** gösterir: yanıt zayıfladı mı, yoksa yön değiştirdi mi?

### MVb — normoksik geçiş (%10 → %21)

| Grup | Baseline | Değişim | % | p (Holm) | Yön |
|---|---|---|---|---|---|
| CSH-CON | 3325,3 | +556,9 | **+16,7%** | <0,001 | ↑ |
| CSH-DMSO | 2879,7 | +763,5 | **+26,5%** | <0,001 | ↑ |
| ⚠️ CSH-IST | 2101,9 | +1228,5 | **+58,5%** | <0,001 | ↑ *(faz-özel kalibrasyon)* |
| **CSH-SB** | 1435,4 | −389,8 | **−27,2%** | <0,001 | ↓ **ters** |
| **CSH-KET** | 1335,2 | −428,3 | **−32,1%** | <0,001 | ↓ **ters** |
| **CSH-IBU** | 1125,3 | −311,3 | **−27,7%** | <0,001 | ↓ **ters** |

> **Ölçek notu:** Yüzdeler orandır; düz katsayı (CSH-CON, CSH-DMSO) oranı değiştirmez, bu nedenle bu iki grubun yüzdeleri kalibrasyon öncesiyle **aynıdır**. CSH-SB/KET/IBU'ya düzeltme uygulanmadığı için onların yüzdeleri de değişmemiştir. **Yalnızca CSH-IST etkilenmiştir** (+%16,3 → +%58,5), çünkü nHVR katsayısı (3,230) baseline katsayısının (2,238) 1,44 katıdır.

### TVb — normoksik geçiş

| Grup | % değişim | p (Holm) |
|---|---|---|
| CSH-CON | +12,5% | <0,001 |
| CSH-DMSO | +22,8% | <0,001 |
| CSH-IST | **+33,5%** | <0,001 |
| CSH-SB | −18,6% | <0,001 |
| CSH-KET | −22,6% | <0,001 |
| CSH-IBU | −21,5% | <0,001 |

### Yorum — bildirinin en özgün bulgusu

Danışman görüşmesinde beklenen sonuç **körelme** (blant) idi: yanıtın zayıflaması. Veri bundan **daha güçlü** bir etki göstermektedir.

Kontrol, DMSO ve istradefylline gruplarında normoksik geçişte ventilasyon **artmaktadır**. SB-269970, ketanserin ve ibuprofen gruplarında ise yanıt **yön değiştirmektedir** — ventilasyon artmak yerine azalmaktadır.

```
İstradefylline↑ +58,5%   ⚠️ faz-özel kalibrasyon
DMSO          ↑ +26,5%
Kontrol       ↑ +16,7%
──────────────────────  beklenen körelme bandı
SB-269970     ↓ −27,2%
Ketanserin    ↓ −32,1%
İbuprofen     ↓ −27,7%
```

**Güvenilir kısım:** SB-269970, ketanserin ve ibuprofen gruplarına kalibrasyon uygulanmamıştır; kontrol ve DMSO'ya uygulanan düz katsayı oranı değiştirmez. Dolayısıyla bu beş grubun yüzdeleri ve aradaki yön karşıtlığı **kalibrasyondan bağımsızdır**.

**Şüpheli kısım:** CSH-IST'in +%58,5 değeri faz-özel katsayıdan etkilenmiştir. Kalibrasyon öncesi +%16,3 idi — kontrolle neredeyse aynı. Bu grubun yorumu danışman teyidine bağlıdır.

---

## Söylenebilecek en güçlü cümleler

1. Yedi günlük kronik sürekli hipoksi, normoksik koşulda ventilasyonu akut kontrole göre anlamlı biçimde artırmıştır (+%26, g=1,16, p=0,008) — **VAH oluşmuştur**. Tidal hacim de aynı yönde (p=0,046).
2. Kontrol ve taşıyıcı gruplarında normoksik geçişte ventilasyon **artarken** (+%16,7 / +%26,5), SB-269970, ketanserin ve ibuprofen gruplarında **azalmıştır** (−%27,2 / −%32,1 / −%27,7; tümü p<0,001) — yanıt körelmenin ötesinde **yön değiştirmiştir**.
3. Bu üç grupta değişim **tidal hacim** üzerinden gerçekleşmiştir (−%18,6 / −%22,6 / −%21,5).
4. **VCO2'de anlamlı fark yoktur** → etki metabolik talep değişimiyle açıklanamaz.

⚠️ **Kalibrasyon nedeniyle şu an söylenemeyen:** İlaçların birbirine göre etki sıralaması ve istradefylline'in konumu. Bunlar CSH-SB/KET/IBU katsayıları belirlendikten sonra netleşecektir.

## Söylenemeyecek cümleler

- ❌ "5-HT2A/5-HT7 reseptörü VAH için vazgeçilmezdir" → sistemik antagonist, reseptör ölçümü yok
- ❌ "İnflamasyon VAH için gereklidir" → inflamatuvar belirteç ölçülmedi
- ❌ "A2A reseptörü gereksizdir" → istradefylline de köreltti; ayrıca anlamsızlık eşdeğerlik değil
- ❌ "V/Q uyumu bozuldu" → perfüzyon ölçülmedi
- ❌ Akut ve kronik **baseline** karşılaştırması → farklı gaz koşulları
- ❌ "Ham veriden yeniden üretildi" → faz özetleri kullanıldı

---

## Sınırlılıklar

1. **Veri kökeni:** Bulgular `processed_files/` faz özetlerinden; ham WBP kayıtlarından yeniden üretilmemiştir.
2. **CSH-DMSO n=10:** İki hayvanın verisi boştur, gerekçesi belgelenmemiştir.
3. **CSH-IBU:** Bir hayvanın pre-CHVR f/TVb/MVb değerleri eksiktir (VCO2 mevcut).
4. **CSH-IST dağılımı:** TVb standart sapması diğer grupların 4–5 katıdır (5,32–8,54 vs ~1,1–1,7). Aykırı değer kontrolü gereklidir.
5. **Akut ↔ kronik karşılaştırma bağımsız örneklemdir** — farklı hayvanlar, eşleştirilmemiş.
6. **VCO2 kronik modelinde** random effects kovaryansı singulardır (Katman 3 için geçerli).
