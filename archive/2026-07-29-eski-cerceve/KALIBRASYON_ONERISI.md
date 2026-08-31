# CSH-IST kalibrasyonu — veri incelemesi ve alternatif öneri

**Tarih:** 28 Temmuz 2026
**Dosyalar:** `processed_5_1_CSH_IST_fR_Vt.xlsx`, `processed_5_2_CSH_IST_V_VCO2.xlsx`
**Amaç:** Verilen katsayıları ham veriyle doğrulamak

---

## Özet

Ham veri incelemesi üç bağımsız kanıtla aynı sonuca ulaşıyor:

> **Ölçek hatası CSH-IST'in son 4 sıçanının tidal hacmindedir. İlk 8 sıçan doğrudur.**

Ayrıca **MVb'de ölçek hatası yoktur** — iki alt grubun ortalamaları birebir aynıdır.

---

## Kanıt 1 — Popülasyon aralığı

TVb baseline (ml/100g), tüm gruplar:

| Grup | Aralık |
|---|---|
| CON | 6,1 – 12,2 |
| DMSO | 7,2 – 10,9 |
| CSH-CON | 7,7 – 12,4 |
| CSH-DMSO | 7,4 – 12,6 |
| CSH-KET | 6,3 – 10,4 |
| CSH-SB | 8,1 – 12,2 |
| CSH-IBU | 6,7 – 10,4 |
| **CSH-IST ilk 8** | **6,2 – 11,6** ✅ |
| **CSH-IST son 4** | **13,3 – 21,2** ❌ |

Diğer 7 grubun 82 sıçanında **hiçbir değer 12,6'yı aşmıyor**. CSH-IST'in son 4'ünün tamamı bu eşiğin üzerinde; RAT9 (21,2) en yüksek normal değerin 1,7 katı.

**İlk 8 popülasyonla uyumlu, son 4 değil.**

---

## Kanıt 2 — MVb ≈ f × TVb tutarlılığı

Pletismografide dakika ventilasyonu, frekans ile tidal hacmin çarpımına eşit olmalıdır.

`MVb / (f × TVb)` oranı, baseline fazı:

| Sıçan | Alt grup | Oran |
|---|---|---|
| RAT1–RAT8 | ilk 8 | **0,90 – 0,99** ✅ |
| RAT9 | son 4 | 0,434 ❌ |
| RAT10 | son 4 | 0,434 ❌ |
| RAT11 | son 4 | 0,438 ❌ |
| RAT12 | son 4 | 0,442 ❌ |

İlk 8'de ilişki korunuyor. Son 4'te MVb, `f × TVb`'nin yarısından az — çünkü TVb ~2,2 kat fazla.

**Tutarsız olan son 4'ün tidal hacmi.**

---

## Kanıt 3 — MVb'de ölçek hatası yok

| Faz | İlk 8 ortalama | Son 4 ortalama | Oran |
|---|---|---|---|
| baseline | 1151,53 | 1151,44 | **1,000** |
| nHVR | 1339,33 | 1339,24 | **1,000** |
| hHVR | 1289,00 | 1289,12 | **1,000** |

İki alt grup virgülden sonra bile aynı. **MVb'ye düzeltme uygulanmamalıdır.**

Verilen MVb katsayıları (2,238 / 3,230 / 2,534) bu veriyle uyuşmuyor; uygulanırsa grup içinde var olmayan bir ayrışma yaratılır.

---

## İki yaklaşımın karşılaştırması

Katsayılar aynı, uygulama yönü farklı.

### Hocanızın yöntemi — ilk 8 × katsayı

| | Sonuç |
|---|---|
| Grup ortalaması | 17,82 |
| Grup aralığı | 13,3 – 25,0 |
| Diğer 82 sıçan | 6,1 – 12,6 |
| **Uyum** | ❌ **12 sıçanın 12'si de popülasyon dışında** |
| Grup içi homojenlik | ✅ sağlanıyor (17,82 vs 17,83) |
| Baseline → nHVR | +%44,4 |

### Alternatif — son 4 ÷ katsayı

| | Sonuç |
|---|---|
| Grup ortalaması | **8,23** |
| Grup aralığı | **6,1 – 11,6** |
| Diğer 82 sıçan | 6,1 – 12,6 |
| **Uyum** | ✅ **tamamı popülasyon içinde** |
| Grup içi homojenlik | ✅ sağlanıyor (8,23 vs 8,23) |
| Baseline → nHVR | +%21,7 |

**Her iki yöntem de grubu homojen yapıyor.** Fark, grubun hangi seviyeye taşındığında.

---

## Katsayıların doğrulanması

Verilen TVb katsayıları, iki alt grubun ham oranıyla birebir örtüşüyor:

| Faz | Son 4 / İlk 8 oranı | Verilen katsayı |
|---|---|---|
| baseline | 2,166 | 2,167 |
| nHVR | 2,571 | 2,570 |
| hHVR | 2,266 | 2,265 |

Katsayılar doğru hesaplanmış. Tartışma konusu **hangi alt gruba uygulanacağı**.

---

## Öneri

| Parametre | Öneri |
|---|---|
| **TVb** | Katsayıları **son 4 sıçana bölerek** uygula (ilk 8'e çarpmak yerine) |
| **MVb** | **Düzeltme uygulama** — ölçek hatası yok |
| **f** | Düzeltme yok (zaten verilmedi) |

Bu uygulandığında CSH-IST grubu hem kendi içinde homojen hem diğer gruplarla karşılaştırılabilir olur ve bildiriye dahil edilebilir.

---

## Danışmana sorulacak

1. **TVb düzeltmesi hangi alt gruba uygulanmalı?** Veri son 4'ün hatalı olduğunu gösteriyor (popülasyon aralığı + MVb/f×TVb tutarlılığı). İlk 8'e uygulanırsa grup tüm çalışmadan kopuyor.

2. **MVb için düzeltme neden gerekli görüldü?** İki alt grubun ortalamaları birebir aynı (1151,53 / 1151,44); veride ölçek farkı görünmüyor.

3. **Son 4 sıçan farklı bir oturumda mı ölçüldü?** Eğer öyleyse o oturumun hacim kalibrasyonu bozuk olabilir — bu, bulguları tam olarak açıklar.

---

## Not

Bu inceleme yalnızca `data/processed_files/` faz özetleri üzerinden yapılmıştır. Ham WBP zaman serisi (`data/raw-data2/`) kullanılmamıştır.
