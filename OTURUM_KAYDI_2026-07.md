# Oturum kaydı — 27–31 Temmuz 2026

**Konu:** TFBD 2026 kongre bildirisi hazırlığı
**Sonuç:** Bildiri gönderildi (danışman kalibrasyonu ve çerçevesiyle)

Bu dosya, tez aşamasına dönüldüğünde sürecin nasıl ilerlediğini ve hangi
kararların neden verildiğini gösterir.

---

## 1. Nereden başladık

Repoda çok sayıda analiz vardı: PCA, KMeans, fenotip sınıflandırması,
feature-tabanlı ANOVA. Bunlar `archive/2026-07-27-pre-reset/` altına alındı;
ana hattın parçası değiller.

Başlangıç durumu:
- Repo çalışmıyordu (numpy mimari uyuşmazlığı) → `.venv` kuruldu, sürümler pinlendi
- Analiz `data/processed_files/` üzerinden yapılıyordu
- 17 test geçiyor

---

## 2. Protokol netleştirildi

Grant + danışman transkripti karşılaştırıldı, uyumlu çıktı.

### Akut protokol (CON, DMSO)

| Excel sütunu | Faz | Gaz | Süre |
|---|---|---|---|
| `NX_Burst` | hipoksik burst | %10 (CO₂ %3) | 5 dk |
| `Baseline` | bazal | %21 (**CO₂ %0,3**) | 30 dk |
| `nHVR` | akut HVR | %10 (CO₂ %3) | 15 dk |
| `hHVR` | post-akut HVR | %21 | 15 dk |

### Kronik protokol (CSH_*)

| Excel sütunu | Faz | Gaz | Süre |
|---|---|---|---|
| `NX_Burst` | normoksik burst | %21 (CO₂ %3) | 5 dk |
| `Baseline` | bazal | %10 (CO₂ %3) | 30 dk |
| `nHVR` | **pre-CHVR** | %21 (CO₂ %3) | 15 dk |
| `hHVR` | **CHVR** | %10 (CO₂ %3) | 15 dk |

⚠️ **Akut bazalde FICO₂ %0,3, diğer tüm fazlarda %3.** Bu, akut HVR'nin
hipoksi + hiperkapni karışımı olduğu anlamına gelir. Danışmana teyit ettirilmeli.

### Danışmanın VAH çerçevesi (transkriptten)

```
akut HVR (%10)      ↔  CHVR (%10)
post-akut HVR (%21) ↔  pre-CHVR (%21)
```

Baseline'lar gruplar arası karşılaştırmada kullanılmaz (akut %21, kronik %10).

---

## 3. Kalibrasyon sorunu — sürecin merkezi

### Olay

Ölçüm sırası: CON, DMSO, CSH-CON, CSH-DMSO → CSH-IST ilk 8 hayvan →
**filtre tıkandı, temizlendi, yeniden kalibre edildi** → CSH-IST son 4 hayvan →
CSH-SB, CSH-KET, CSH-IBU.

### Keşif: processed_files zaten çarpılmıştı

`data/processed_files/` ile Desktop'taki ham veri karşılaştırıldı. İşlenmiş
dosyalarda MVb ve TVb **zaten** faz-özel katsayılarla çarpılmıştı
(Baseline 2,238 · nHVR 3,230 · hHVR 2,594). f ve VCO2 dokunulmamış.

Bu nedenle analiz hattı `src/build_from_raw.py` ile **ham veriden** yeniden kuruldu.
Üst üste çarpma hatası artık yapısal olarak imkânsız.

### Katsayıların analize etkisi (belgelendi)

| | Bazal | Pre-CHVR | Yön |
|---|---|---|---|
| Ham veri | 664 | 537 | **azalma** |
| Faz-özel katsayılı | 1486 | 1735 | **artış** |

VAH testi:

| Kalibrasyon | Fark | p |
|---|---|---|
| Yok | +%1,4 | 0,87 |
| Düz (2,238 her faza) | +%1,4 | 0,87 |
| **Faz-özel (uygulanan)** | **+%26,2** | **0,008** |

Akut %21 fazı ×2,594, kronik %21 fazı ×3,230 → oran 1,245 → görünen farkın
kaynağı bu.

### Ek bulgular

- **Filtre etkisi doğrusal değil:** IST son4/ilk8 oranı fazdan faza 2,1–3,2
  arasında değişiyor. Frekans de etkilenmiş (1,00 → 1,20) — hacim kalibrasyonu
  frekansı etkilememeliydi.
- **IST alt kümeleri arasında istatistiksel fark yok** (p=0,116); farkı büyük
  ölçüde tek bir hayvan yaratıyor (RAT11, +%72,7).
- **Sıcaklık/nem sensörü:** CSH-IST ve CSH-KET'te Tc=25,00 ve RH=30,00 sabit
  (SD=0) — sensör okumamış, yazılım varsayılan kullanmış. Diğer gruplarda
  gerçek ölçüm var (RH %50–76). Drorbaugh–Fenn bu değerleri kullandığı için
  o iki grupta hacim hesabı etkilenmiş olabilir.

Ayrıntılı kanıt: [bildiri/KALIBRASYON_NOTU.md](bildiri/KALIBRASYON_NOTU.md)

---

## 4. Kalite kontrolü

Objektif kural uygulandı: `MVb ≈ f × TVb` (0,80–1,20 aralığı).
**72 hayvanın 72'si geçti.** Hiçbir hayvan dışlanmadı.

Ham veride CSH-DMSO 12 hayvan — işlenmiş dosyada 10 görünüyordu.

---

## 5. Verilen kararlar

| Karar | Gerekçe |
|---|---|
| Analiz ham veriden başlar | processed_files zaten çarpılmış, çift uygulama riski |
| Danışmanın faz-özel katsayıları uygulandı | Kalibrasyon kararı PI yetkisinde |
| Yöntemde kalibrasyon açıkça belirtildi | Okuyanın değerlendirebilmesi için |
| Hayvan dışlanmadı | Objektif gerekçe yok; sonuca bakarak çıkarmak veri seçimi olur |
| Akut grup bildiride kullanıldı | Danışmanın çerçevesi böyle |

---

## 6. Gönderilen bildiri

**Bulgular:**
- VAH: normokside kronik 1734,7 vs akut 1374,4 (+%26,2; p=0,008)
- İlaç körelmesi (%21): ibuprofen −916,9 · ketanserin −827,7 · SB −689,1 ·
  istradefylline −395,4 (tümü p≤0,002)
- DMSO kontrolden farksız (p=0,265)

**Etik kurul:** 23092

**Dosyalar:** `bildiri/OZET_TR.md`, `ABSTRACT_EN.md`, `SEKIL_1.png`

---

## 7. ⚠️ Tez için bilinmesi gerekenler

**Bildirinin bulgusu uygulanan kalibrasyona bağlıdır.**

- Katsayısız veya düz katsayıyla VAH çıkmıyor (+%1,4; p=0,87)
- Ham veride kronik grup normoksiye geçerken ventilasyonu **azaltıyor** (−%19,1)
- Faz-özel katsayı bu azalmayı artışa çeviriyor

Bu, kalibrasyon doğruysa sorun değil. Doğrulanmazsa, basılı bir iddiayla
çelişme riski var.

### Yapılacak ilk iş: kalibrasyon kaydı

Laboratuvarda (FinePointe veya Biosystems XA — hangisi kullanıldığı teyit edilmeli):

1. Filtre değişimi **öncesi ve sonrası** kalibrasyon değerleri
2. Kalibrasyon **kaç noktalı**? (0,2 / 0,5 / 1,0 ml gibi birden çok hacim mi?)
3. Grupların **ölçüm tarihleri**
4. IST ve KET'te sıcaklık/nem sensörü neden okumamış?

**Kritik:** Çok noktalıysa filtrenin etkisinin doğrusal olup olmadığı test
edilebilir. Doğrusalsa gruplar arası karşılaştırma sağlam zemine oturur.

### Kayıt bulunduğunda

1. `src/build_from_raw.py` içindeki `_PI` sözlüğünü gerçek katsayılarla güncelle
2. Doğrusallık testini çalıştır
3. Sonuca göre tez çerçevesini kararlaştır

Mevcut katsayılar **tahmindir** — IST grubunun ilk 8 / son 4 oranından
türetilmiştir, kalibrasyon kaydından değil.

---

## 8. Repo yapısı

```
src/build_from_raw.py     ham veri → kalibre analiz seti (katsayılar burada)
src/vah_analysis.py       üç katmanlı analiz
run_vah_analysis.py       çalıştırıcı
bildiri/                  özetler, şekil, kalibrasyon notu, protokol
archive/2026-07-27-...    eski feature-tabanlı analiz (PCA/KMeans/ANOVA)
archive/2026-07-29-...    eski bildiri çerçevesi
archive/2026-07-31/       gönderim rehberi, durum notu
OGRENME_GUNLUGU.md        öğrenilen kavramlar
```

### Yeniden üretim

```bash
.venv/bin/python -m src.build_from_raw     # veri seti
.venv/bin/python bildiri/make_figure.py    # Şekil 1
.venv/bin/python -m pytest tests/ -q       # 17 test
```

---

## 9. Açık kalan sorular

1. Kalibrasyon kaydı — en öncelikli
2. Akut bazalde CO₂ %0,3 doğru mu? (akut–kronik karşılaştırmasını etkiler)
3. IST/KET'te sıcaklık-nem sensörü durumu
4. Grupların ölçüm tarihleri
5. Bu verilerin daha önce yayımlanıp yayımlanmadığı
6. Grant'te n=18 planlanmış, elde 12 var — neden?
