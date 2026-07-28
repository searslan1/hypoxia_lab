# Uygulanan protokol — üçlü karşılaştırma

**Sürüm:** 27 Temmuz 2026
**Amaç:** Grant (planlanan), danışman transkripti (anlatılan) ve repo (fiilen elimizde olan) arasındaki farkı görünür kılmak.

> **Temel kural:** Grant planlanan büyük projeyi, transkript hocanın biyolojik yorumunu, repo ise fiilen analiz edilebilen veriyi gösterir. Bunlar birbirine eşitlenmemelidir. Bildiri **yalnızca repo sütununu** iddia eder.

---

## 1. Faz eşlemesi (KRİTİK)

Repodaki sütun isimleri fizyolojik faz adlarıyla birebir aynı değil. Doğru eşleme:

| Repo sütunu | Excel başlığı | Gerçek faz | Gaz | Süre |
|---|---|---|---|---|
| `baseline` | baseline | Kronik baseline | %10 O₂ | 30 dk |
| `normoxia_response` | `pre_hhvr` / `nhvr` | **Pre-CHVR** | **%21 O₂** | 15 dk |
| `hypoxia_response` | `hhvr` | **CHVR** | **%10 O₂** | 15 dk |

Kaynak: [src/parser.py:23-27](../src/parser.py#L23-L27) + danışman transkripti.

**Dikkat:** `normoxia_response` ismi "normoksiye yanıt" gibi okunuyor; fizyolojik olarak bu kronik hipoksiden **normoksiye çıkış** fazıdır. `hypoxia_response` ise asıl aklimatizasyon yanıtı olan **CHVR**'dir. Bildiride repo isimleri değil, fizyolojik adlar kullanılacaktır.

### Akut protokol

| Repo sütunu | Gerçek faz | Gaz | Süre |
|---|---|---|---|
| `baseline` | Normoksik baseline | %21 O₂ | 30 dk |
| `hvr` | Akut HVR | %10 O₂ | 15 dk |
| `post` | Post-akut HVR | %21 O₂ | **? — DOĞRULANMALI** |

### Gaz dizileri ters

- **Akut:** %21 → %10 → %21
- **Kronik:** %10 → %21 → %10

Bu nedenle akut ve kronik baseline **doğrudan karşılaştırılamaz** (biri %21, diğeri %10). Bildiri bu karşılaştırmayı yapmaz.

---

## 2. Grup karşılaştırması

| Grup | Grant planı | Grant doz | Repo ham n | Repo analiz n | Durum |
|---|---|---|---|---|---|
| NX-CON (`CON`) | n=18, %21, ilaç yok | — | 12 | **12** | ✅ |
| NX-DMSO (`DMSO`) | n=18, %21, vehicle | ~%40 DMSO/%60 SF | 12 | **12** | ✅ |
| CSH-CON | n=18, %10, ilaç yok | — | 12 | **12** | ✅ |
| CSH-DMSO | n=18, %10, vehicle | ~%40 DMSO/%60 SF | 12 | **10** | ⚠️ **2 hayvan boş** |
| CSH-KET | n=18, 5-HT2A | Ketanserin 1 mg/kg i.p. | 12 | **12** | ✅ |
| CSH-SB | n=18, 5-HT7 | SB-269970 4 mg/kg i.p. | 12 | **12** | ✅ |
| CSH-IST/KW | n=18, A2A | İstradefylline 4 mg/kg i.p. | 12 | **12** | ✅ |
| CSH-IBU | n=18, COX | İbuprofen 4 mg/kg i.p. | 12 | **12*** | ⚠️ 1 hayvan pre-CHVR eksik |

\* IBU'da 1 hayvanın pre-CHVR fazında f/TVb/MVb eksik (VCO2 mevcut) → o parametrelerde n_obs=35 yerine 34.

### Grant'te olup repoda OLMAYAN gruplar

Grant KET+IBU, SB+IBU, KW+IBU kombinasyon gruplarını planlıyor. **Bu gruplar veri setinde yok.** Bildiride varmış gibi yazılmayacak.

### Grant n=18 vs repo n=12

Grant her grup için n=18 planlamış; elimizde grup başına 12 kayıt var. Bu fark açıklanmamış — planlanan ile yürütülen arasındaki normal fark olabilir, ya da veri setinin bir alt kümesi olabilir. **Danışmana sorulmalı.**

---

## 3. Bildiride kullanılacak kesin n

| Protokol | Grup sayısı | Denek | Model gözlemi |
|---|---|---|---|
| Akut | 2 (CON, DMSO) | **24** | 72 |
| Kronik | 6 | **70** | 209 (VCO2: 210) |

Kronik 70 = (12×5) + 10. CSH_DMSO'da RAT3 ve RAT4 satırları var ama **tüm değerleri boş**.

---

## 4. Ölçüm sistemi (Grant'ten)

- Tüm-vücut pletismografisi, Buxco Electronics
- Biosystems XA yazılımı
- Drorbaugh–Fenn tidal hacim hesabı
- MFC-4 Sable Systems gaz akış kontrolü
- Sierra SideTrak 840 akış valfleri

**Birimler:**
- MVb: ml·dk⁻¹·100 g⁻¹
- f: nefes/dakika
- TVb: ml/100 g
- VCO2: metabolik değişken (birim doğrulanmalı)

---

## 5. Veri kökeni sınırı

Bildirinin tüm bulguları `data/processed_files/` üzerinden üretilmiştir. Bu dosyaların ham WBP kayıtlarından hangi zaman pencereleri ve temizleme kurallarıyla üretildiği **izlenebilir değildir**.

Bildiri için kabul edilebilir (bunlar danışmanın kendi işlediği faz özetleridir), fakat "ham veriden yeniden üretildi" **denemez**. Ham veri doğrulaması tez aşamasına (LSTM hattı) bırakılmıştır.
