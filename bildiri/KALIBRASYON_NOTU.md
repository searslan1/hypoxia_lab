# Kalibrasyon sorunu — kanıt dosyası

**Tarih:** 29 Temmuz 2026
**Amaç:** Neden gruplar arası farmakolojik iddia kurulamadığını belgelemek.

---

## Olayın kendisi

Ölçümler sırayla alınmış:

1. CON, DMSO, CSH-CON, CSH-DMSO
2. CSH-IST'in **ilk 8 hayvanı**
3. ⚠️ **Filtre tıkandı, temizlendi, cihaz yeniden kalibre edildi**
4. CSH-IST'in **son 4 hayvanı**
5. CSH-SB, CSH-KET, CSH-IBU

Yani veri ikiye bölünmüş: **tıkalı filtre** ve **temiz filtre**.

---

## Kanıt 1 — Etki doğrusal değil

CSH-IST grubu tam sınırda: aynı ilaç, aynı protokol, farklı cihaz durumu.

Son 4 / ilk 8 oranı:

| Parametre | NX_Burst | Baseline | nHVR | hHVR |
|---|---|---|---|---|
| MVb | 2,35 | 2,24 | **3,23** | 2,59 |
| TVb | 2,14 | 2,17 | **2,57** | 2,27 |
| **f** | 1,08 | 1,00 | **1,20** | 1,08 |

**Basit ölçek kayması olsaydı tek bir sayı olurdu.** Değil — oranlar 2,1 ile 3,2 arasında değişiyor.

**Frekans de etkilenmiş** (1,00 → 1,20). Frekans nefes sayımıdır; hacim kalibrasyonundan etkilenmemesi gerekir. Etkilendiyse filtre sinyalin kendisini bozmuştur.

**Sonuç:** Tek bir katsayıyla düzeltilemez.

---

## Kanıt 2 — Cihaz durumu, ilaç etkisi kadar fark üretiyor

CSH-IST grubunda hipoksik yanıt (preCHVR → CHVR):

| | HVR |
|---|---|
| İlk 8 (tıkalı filtre) | **+%21,0** |
| Son 4 (temiz filtre) | **−%3,9** |
| **Fark** | **25 puan** (p=0,014) |

Aynı ilaç. Aynı protokol. Sadece cihaz durumu farklı.

Karşılaştırma — ketanserin ile kontrol arasındaki fark:

| | HVR |
|---|---|
| CSH-CON (tıkalı) | +%16,4 |
| CSH-KET (temiz) | +%45,6 |
| **Fark** | **29 puan** |

**Cihaz durumu 25 puan, "ilaç etkisi" 29 puan.** Ayırt edilemez.

---

## Kanıt 3 — Aynı cihaz durumundaki gruplar arasında fark yok

**Temiz filtreyle ölçülenler:**

| Grup | HVR |
|---|---|
| CSH-SB | +%33,2 |
| CSH-KET | +%45,6 |
| CSH-IBU | +%32,1 |

One-way ANOVA: **p=0,178** — fark yok.

**Tıkalı filtreyle ölçülenler:**

| Grup | HVR |
|---|---|
| CSH-CON | +%16,4 |
| CSH-DMSO | +%13,4 |

Fark yok (p=0,62).

**Örüntü:** Grup içinde fark yok; iki blok arasında fark var. Bu, ilaç değil ölçüm koşulu imzasıdır.

---

## Danışmanın katsayıları neden çalışmıyor

Uygulanan katsayılar faz-özeldi:

| Faz | Katsayı |
|---|---|
| Baseline | 2,238 |
| nHVR | **3,230** |
| hHVR | 2,594 |

Kalibrasyon düzeltmesi **ölçeği** değiştirir, **yönü** değiştirmez. Faz-özel katsayı uygulanınca:

| | Baseline | preCHVR | Yön |
|---|---|---|---|
| Ham veri | 664 | 537 | **azalma** |
| Faz-özel katsayılı | 1486 | 1735 | **artış** |

Yön ters dönüyor. Bu düzeltme değil, verinin yeniden yazılmasıdır.

Ayrıca bu katsayılar VAH'ı "yaratıyor": akut %21 fazı ×2,594, kronik %21 fazı ×3,230 ile çarpılmış. Oran 1,245 — görünen "+%26 VAH" tam olarak buradan geliyor. Kalibrasyonsuz ham veride VAH yok (+%1,4; p=0,87).

---

## Uygulanan çözüm (29 Temmuz 2026)

Danışmanın verdiği katsayılar **kabul edildi**, yalnızca uygulama biçimi düzeltildi:

| | Danışmanın uygulaması | Uygulanan |
|---|---|---|
| Bazal | ×2,238 | ×2,238 |
| Pre-CHVR | ×3,230 | **×2,238** |
| CHVR | ×2,594 | **×2,238** |

TVb için tüm fazlara ×2,167.

**Gerekçe:** Kalibrasyon düzeltmesi ölçeği düzeltir, fazlar arası ilişkiyi değiştirmemelidir. Baseline fazı 30 dakikalık kararlı hâl ölçümü olduğu için en güvenilir tahmindir (diğer fazlar 5–15 dakikalık geçiş dönemleri).

**Uygulandığı gruplar:** CON, DMSO, CSH-CON, CSH-DMSO ve CSH-IST'in ilk 8 hayvanı (filtre değişimi öncesi ölçülenler). Diğerleri dokunulmadı.

**Sonuca etkisi:** Yüzde değişimler değişmedi (düz katsayı oranı korur). Yalnızca mutlak sayılar ortak ölçeğe geldi.

---

## Hayvan dışlama — yapılmadı

Objektif kalite kuralı uygulandı: `MVb ≈ f × TVb` fizyolojik tutarlılığı (0,80–1,20 aralığı).

**72 hayvanın 72'si de kuralı geçti.** Dışlanacak hayvan yok.

Sonuca bakarak hayvan çıkarmak veri seçimi olur; yapılmadı.

---

## Ayakta kalan bulgu

Kalibrasyondan **bağımsız** tek örüntü:

Kronik hipoksiden normoksiye geçişte ventilasyon **69 hayvanın 64'ünde azaldı** (ortalama −%20,4; p<0,001).

Bu bulgu **her iki cihaz durumunda da aynı yönde** — dolayısıyla ölçüm sorunundan bağımsız. Özet bunun üzerine kurulmuştur.

---

## Çözülmesi gerekenler

1. **Kalibrasyon kaydı** — filtre değişimi öncesi ve sonrası değerler. Çok noktalıysa (0,2 / 0,5 / 1,0 ml) doğrusallık test edilebilir.
2. **Ölçüm tarihleri** — grupların hangi gün ölçüldüğü.
3. **CO₂ teyidi** — Grant'te akut baseline FICO₂ %0,3, kronik fazlar %3. Bu fark akut–kronik karşılaştırmasını da geçersiz kılıyor.

---

## Yeniden üretim

```bash
.venv/bin/python -m src.build_from_raw
```

Ham veri: `TEZ ÖNERİ/datahypoxia/raw-data` (repoya dahil değil).
