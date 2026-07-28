# Kongre bildirisi — TFBD 2026

**Kongre:** 7–10 Ekim 2026, Malatya
**Özet son tarihi:** 31 Temmuz 2026
**Kategori:** Solunum Sistemi Fizyolojisi
**Durum:** 🟡 Taslak v2 (danışman çerçevesi) — onay bekliyor

---

## Görüşme için okuma sırası

1. **[ANLATIM.md](ANLATIM.md)** ← kendi cümlelerinizle kurulmuş konuşma metni. Görüşmeden hemen önce bunu okuyun.
2. **[DANISMAN_SORULARI.md](DANISMAN_SORULARI.md)** ← görüşmede elinizde bu olsun.
3. [SUNUM_METNI.md](SUNUM_METNI.md) — daha ayrıntılı versiyon, hocanızın literatürüyle bağlantılar
3. [SEKIL_1_VAH.png](SEKIL_1_VAH.png) — ana bulgu grafiği
4. [OZET_TR.md](OZET_TR.md) — Türkçe özet
5. [BULGULAR.md](BULGULAR.md) — soru gelirse tam sayı tablosu

### Şekli anlatma sırası

| Panel | Söyleyeceğiniz |
|---|---|
| **A** | "Sol tarafta ikisi de normal havada, kronik grup akuttan yüksek — VAH bu. Sağda akut yüksek çünkü ilk hipoksi şoku, kronik hayvan adapte olmuş." |
| **B** | "Burada her grup kendi baseline'ıyla kıyaslanıyor. Sıfırın üstü artış, altı azalma. Kontrol ve DMSO yukarı; SB, ketanserin, ibuprofen aşağı. Körelmenin ötesinde — yanıt yön değiştirmiş." |

**İstradefylline sorulursa:** "Hocam o grupta faz-özel kalibrasyon var — nHVR katsayısı baseline'ın 1,44 katı. Bu, grubun artışını %16'dan %58'e taşıyor. Katsayının kaynağını netleştirene kadar bulguya almadım."

---

## Analiz çerçevesi — danışman görüşmesi esas alındı

VAH, akut kontrol ile kronik kontrolün **eşleşen gaz koşullarında** karşılaştırılmasıyla gösterilir. Baseline'lar gruplar arası karşılaştırmada kullanılmaz.

| Katman | Karşılaştırma | Yöntem |
|---|---|---|
| 1 | Akut kontrol ↔ kronik kontrol | Welch t + Hedges' g |
| 2 | İlaç grupları ↔ CSH-CON (aynı faz) | Welch t + Hedges' g |
| 3 | Her grup kendi baseline'ına göre | Karma model |

Katman 1–2 danışmanın çerçevesi; katman 3 yanıtın yönünü (körelme mi, tersine dönme mi) göstermek için eklendi.

---

## Ana bulgular

**1. VAH oluştu.** Normoksik koşulda (%21 O₂) kronik kontrol, akut kontrolden anlamlı yüksek: 3882,2 vs 3075,8 ml·dk⁻¹·100g⁻¹ (g=1,16; p=0,008). Tidal hacim de aynı yönde (p=0,046).

**2. Üç grupta yanıt ters döndü.** Kontrol ve DMSO'da normoksik geçişte ventilasyon artarken (+%16,7 / +%26,5), SB-269970, ketanserin ve ibuprofen'de azaldı (−%27,2 / −%32,1 / −%27,7; tümü p<0,001). Körelmenin ötesinde.

**3. Değişim tidal hacim üzerinden.** Frekansta karşılık gelen değişim yok.

**4. VCO2'de fark yok** → etki metabolik değil.

---

## ⚠️ Kalibrasyon durumu (28 Temmuz)

| Grup | MVb | TVb |
|---|---|---|
| CON, DMSO, CSH-CON, CSH-DMSO | ×2,238 | ×2,167 |
| CSH-IST ilk 8 hayvan | faz-özel (2,238 / **3,230** / 2,534) | faz-özel |
| CSH-SB, CSH-KET, CSH-IBU | **yok** | **yok** |

**Sonuçları:**

- ✅ **Panel A güvenli** — akut ve kronik kontrolün ikisi de aynı katsayıyla düzeltildi
- ✅ **Panel B güvenli** (5 grup) — düz katsayı oranı değiştirmez; SB/KET/IBU zaten dokunulmadı
- ❌ **Gruplar arası mutlak düzey paneli çıkarıldı** — CSH-CON düzeltilip SB/KET/IBU düzeltilmediği için etki büyüklükleri yapay olarak g=−6'ya çıkıyor
- ⚠️ **İstradefylline bildiriden çıkarıldı** — faz-özel katsayı grup içi artışı +%16'dan +%58'e taşıyor

---

## Dosyalar

| Dosya | İçerik |
|---|---|
| [OZET_TR.md](OZET_TR.md) | Türkçe özet, 295/300 kelime |
| [ABSTRACT_EN.md](ABSTRACT_EN.md) | İngilizce özet |
| [DANISMAN_SORULARI.md](DANISMAN_SORULARI.md) | Öngörü karşılaştırması + 14 soru + 6 karar |
| [PROTOKOL.md](PROTOKOL.md) | Grant / transkript / repo karşılaştırması, faz eşlemesi |
| [BULGULAR.md](BULGULAR.md) | Üç katmanın tam sayı tabloları |
| [SEKIL_1_VAH.png](SEKIL_1_VAH.png) | Panel A: VAH kanıtı · Panel B: körelme · Panel C: yanıtın yönü |
| [make_figure_vah.py](make_figure_vah.py) | Şekli yeniden üretir |

---

## Tartışılacak iki nokta

**Kalibrasyon katsayıları.** SB, ketanserin ve ibuprofen için katsayı verilmedi; kontrol ise ×2,238 ile düzeltildi. Bu, gruplar arası mutlak karşılaştırmayı geçersiz kılıyor (g=−6). Ayrıca istradefyllinde faz-özel katsayı (nHVR 3,230 vs baseline 2,238) grubun artışını %16'dan %58'e taşıyor. İkisi de görüşmede netleşmeli — bkz. [DANISMAN_SORULARI.md](DANISMAN_SORULARI.md) B0.

**Körelme mi, tersine dönme mi?** Hocanız "blant" bekliyordu; veri daha güçlüsünü gösteriyor. Öne çıkarma derecesi kararlaştırılacak.

---

## Kalan iş

- [ ] **28 Tem** — Danışman görüşmesi
- [ ] **29–30 Tem** — Yöntem/n kesinleştirme, gerekirse İST duyarlılık analizi
- [ ] **29–30 Tem** — Kongre kaydı (sunacak yazar için zorunlu)
- [ ] **31 Tem** — Gönderim

---

## Yeniden üretim

```bash
.venv/bin/python run_vah_analysis.py           # üç katman → outputs/vah_*.csv
.venv/bin/python bildiri/make_figure_vah.py    # Şekil 1
.venv/bin/python -m pytest tests/ -q           # 17 test
```

---

## Bu bildiride yapılmayanlar

- LSTM / yapay zekâ yok → teze kalıyor
- Fenotip, PCA, kümeleme yok → arşivlendi
- Mekanizma dili yok ("vazgeçilmezdir" denmiyor)
- Akut–kronik **baseline** karşılaştırması yok → farklı gaz koşulları
- Ham zaman serisi analizi yok → Ağustos
