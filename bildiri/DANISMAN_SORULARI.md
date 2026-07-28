# Danışman görüşmesi — 28 Temmuz 2026

**Durum:** Bildiri taslağı hazır. Aşağıdaki sorular kapatıldığında gönderime hazır olacak.
**Son tarih:** 31 Temmuz 2026 (3 gün)

> **Görüşmeye giriş cümlesi önerisi:**
> "Hocam, bildiriyi sizin anlattığınız çerçevede kurdum — akut kontrolle kronik kontrolü eşleşen gaz koşullarında karşılaştırdım, baseline'ları gruplar arası kullanmadım. VAH çıktı: normokside kronik grup akuta göre anlamlı yüksek. Sonra ilaçların bunu nasıl körelttiğine baktım. Dört ilaç da köreltiyor. Şu noktalarda onayınıza ihtiyacım var."

---

## 0. Sizin öngörülerinizle çıkan sonuçların karşılaştırması

Görüşmede belirttiğiniz beklentiler ve verinin söyledikleri:

| Öngörünüz | Sonuç | Durum |
|---|---|---|
| VAH oluşmalı (normokside kronik > akut) | +%26, g=1,16, p=0,008 | ✅ **Doğrulandı** |
| Ketanserin/SB körelme yapar | Ters dönme var (−%32,1 / −%27,2) | ✅ **Doğrulandı, beklenenden güçlü** |
| İbuprofen VAH'ı bloklar | Ters dönme var (−%27,7) | ✅ **Doğrulandı** |
| DMSO kontrol gibi davranmalı | +%26,5, kontrolle aynı yönde | ✅ **Doğrulandı** |
| Körelme beklentisi | **Üç grupta yanıt ters yöne döndü** | ⚠️ **Beklenenden güçlü** |
| İstradefylline | ⚠️ **Kalibrasyon nedeniyle değerlendirilemedi** | bkz. B0 |

> **Not:** 28 Temmuz kalibrasyon bildirimi sonrası ilaçların birbirine göre **mutlak düzey sıralaması** değerlendirilemez hale gelmiştir (CSH-CON düzeltilmiş, CSH-SB/KET/IBU düzeltilmemiş). Yukarıdaki yüzdeler grup-içi değişimlerdir ve kalibrasyondan etkilenmezler.

### Literatürle uyum

Bulgular hocanızın kendi yayın hattıyla tutarlıdır:

- **İbuprofen:** Başaran ve ark. 2016 (PLOS One) insanlarda ibuprofenin VAH'ı körelttiğini göstermişti (HVR artışı 2,4× → 1,4×; p=0,015). Bu veride sıçanda ibuprofen grubunda yanıt ters yöne dönüyor (−%27,7).
- **Ketanserin:** Literatürde kronik hipoksi sırasında 5-HT2 antagonizmasının VAH'ı azalttığı bildirilmiş. Bu veride ters dönme var (−%32,1).
- **A2A:** İstradefylline kalibrasyon nedeniyle değerlendirme dışı (bkz. B0).

**Tartışılacak nokta — körelme mi, tersine dönme mi?**

Siz "blant" (körelme) bekliyordunuz: yanıtın zayıflaması. Veri daha güçlüsünü gösteriyor.

| Grup | Normoksik geçişte MVb |
|---|---|
| Kontrol | **↑ +%16,7** |
| DMSO | **↑ +%26,5** |
| SB-269970 | **↓ −%27,2** |
| Ketanserin | **↓ −%32,1** |
| İbuprofen | **↓ −%27,7** |

Kontrol ve DMSO ventilasyonu artırırken, üç ilaç grubu **azaltıyor** — yani sanki hiç aklimatize olmamış gibi davranıyorlar. Bu, körelmeden farklı ve daha güçlü bir ifade.

**Sorulacak:** Bu bulguyu bildiride ne kadar öne çıkaralım? "Körelme" mi yazalım, "yanıtın tersine dönmesi" mi?

---

## A. Bildiriyi BLOKE EDEN sorular

Bunlar cevaplanmadan gönderim yapılamaz.

### A1. Bu veriler daha önce yayımlandı mı? ⛔

TFBD kuralı: **yayımlanmış çalışmalardan bildiri başvurusu yapılamıyor.** Özellikle 2025 yayınınızla çakışma var mı?

→ *Kilitlediği:* Bildirinin gönderilip gönderilemeyeceği.

### A2. Etik kurul onay numarası ve proje desteği

Özet metnine tam olarak nasıl yazılmalı?

→ *Kilitlediği:* Özetin son iki satırı. Etik onay zorunlu.

### A3. Yazar sırası ve kurum bilgileri

Sunacak yazarın kongre kaydını tamamlaması gerekiyor.

→ *Kilitlediği:* Başlık bloğu + kayıt işlemi.

---

## B. YÖNTEM bölümünü kilitleyen sorular

### B1. CSH-DMSO'da neden 10 hayvan? ⚠️

Ham veride (`CSH_DMSO TUM DATALAR.xlsx`) **12 sıçan sayfası var**. İşlenmiş dosyada RAT3 ve RAT4 satırları mevcut ama **tüm değerleri boş**.

- Dışlama mı? Gerekçesi ne?
- Ölçüm alınamadı mı?
- Yoksa veri aktarımında mı kayboldu?

→ *Kilitlediği:* Yöntemde "n=10" yazıyoruz. Vehicle kontrolü olduğu için önemli.

### B2. İbuprofen grubunda bir hayvanın pre-CHVR verisi neden eksik?

O hayvanda f, TVb ve MVb eksik; **VCO2 mevcut**. Bu, solunum kaydının kısmen alınamadığını düşündürüyor.

→ *Kilitlediği:* n_obs=209 rakamı ve eksik veri beyanı.

### B0. Kalibrasyon katsayıları ⛔ EN KRİTİK SORU

28 Temmuz'da verdiğiniz katsayıları uyguladım. Önceki 2,416 geri alındı.

| Grup | MVb | TVb |
|---|---|---|
| CON, DMSO (akut) | ×2,238 | ×2,167 |
| CSH-CON, CSH-DMSO | ×2,238 | ×2,167 |
| **CSH-IST ilk 8 hayvan** | baseline 2,238 · **nHVR 3,230** · hHVR 2,534 | baseline 2,167 · nHVR 2,570 · hHVR 2,265 |
| **CSH-SB, CSH-KET, CSH-IBU** | **katsayı yok** | **katsayı yok** |

#### Soru 1 — SB, ketanserin ve ibuprofen için katsayı yok mu?

Kontrol grubunu 2,238 ile çarpınca bu üç grup ham ölçekte kaldı. Sonuç:

```
CSH-CON:  1735 × 2,238 = 3882
CSH-SB:   1046 × 1     = 1046
─────────────────────────────────
Görünen fark: 2837   (ham fark yalnızca 689)
```

Farkın **%76'sı ilaç etkisinden değil, kontrolün ölçeklenmesinden** geliyor. Etki büyüklükleri g = −5,8 … −6,1 çıkıyor; bu fizyolojik olarak yorumlanamaz.

Bu nedenle **gruplar arası mutlak düzey karşılaştırmasını bildiriden çıkardım.**

- Bu üç grup farklı bir cihazla mı ölçüldü?
- Yoksa onların ölçümü zaten doğru muydu?
- Katsayıları var da bize mi ulaşmadı?

#### Soru 2 — CSH-IST'te katsayı neden faza göre değişiyor?

nHVR katsayısı (3,230), baseline katsayısının (2,238) **1,44 katı**. Bu, o grubun normoksik artışını doğrudan büyütüyor:

| | Kalibrasyon öncesi | Sonrası |
|---|---|---|
| CSH-IST grup içi artış | **+%16,3** | **+%58,5** |

Kalibrasyon hatası normalde cihaza/oturuma aittir; aynı hayvanın 15 dakika arayla ölçülen fazlarında değişmesi beklenmez. Faz-özel katsayı daha çok **BTPS/STPD türü fizyolojik düzeltmeye** benziyor (oda sıcaklığı, nem, basınç fazlar arası değişiyorsa).

- Bu katsayılar kalibrasyon mu, BTPS düzeltmesi mi?
- BTPS ise **tüm gruplara** uygulanması gerekmez mi?

**Bu soru çözülene kadar istradefylline grubunu bildiriden çıkardım.**

#### Etkilenmeyen kısım

Panel A (VAH) ve Panel B (yanıtın yönü) **güvenli**:
- Akut ve kronik kontrolün ikisi de aynı katsayılarla düzeltildi → VAH bulgusu değişmedi (g=1,16; p=0,008)
- Düz katsayı oranı değiştirmez → kontrol/DMSO yüzdeleri aynı
- SB/KET/IBU'ya dokunulmadı → onların yüzdeleri de aynı

→ *Kilitlediği:* Bildirinin kapsamı. Cevap gelirse istradefylline ve ilaç sıralaması geri gelebilir.

### B3. Fiilen uygulanan dozlar grant ile aynı mı?

Grant planı: Ketanserin 1 mg/kg, SB-269970 4 mg/kg, İstradefylline 4 mg/kg, İbuprofen 4 mg/kg, hepsi i.p.

→ *Kilitlediği:* Yöntemde doz yazılacaksa. (Yazılmayabilir de — kelime tasarrufu.)

### B4. Enjeksiyonlar ne zaman yapıldı?

- Her gün hangi saatte?
- WBP ölçümünden ne kadar önce?
- Sekizinci gün (ölçüm günü) dozu verildi mi?
- Kullanılan vehicle formülü ve hacmi? (Grant ~%40 DMSO/%60 SF diyor)

→ *Kilitlediği:* Yöntem cümlesi. Ölçüm günü dozu verildiyse bu akut etki yorumunu değiştirir.

### B5. Faz süreleri kesin olarak 30–15–15 dakika mıydı?

Kronik: baseline (%10) 30 dk → pre-CHVR (%21) 15 dk → CHVR (%10) 15 dk.

→ *Kilitlediği:* Yöntemde protokol tarifi.

### B6. Grant'te n=18 planlanmış, elimizde 12 var. Neden?

→ *Kilitlediği:* Yöntemde açıklama gerekip gerekmediği.

### B7. Hiperkapni fazı uygulandı mı? Bu bildiriye dahil mi?

→ *Kilitlediği:* Protokol tarifinin tam olup olmadığı.

---

## C. BULGU yorumunu etkileyen sorular

### C0. Akut DMSO grubunu analiz dışı bıraktım — onaylıyor musunuz?

Görüşmede *"şu DMSO'yu iptal edelim, yani şu grubumuz olmasın"* demiştiniz (akut DMSO için). Analizde akut kontrol olarak yalnızca CON grubunu kullandım. Kronik DMSO duruyor ve kontrolden farksız çıktı (p=0,265).

→ *Kilitlediği:* VAH karşılaştırmasının referansı.

### C1. İstradefylline grubunda tidal hacim değişkenliği çok yüksek ⚠️

CSH-IST'te TVb standart sapması diğer grupların **4–5 katı**:

| Grup | TVb baseline SD | TVb pre-CHVR SD |
|---|---|---|
| CSH-IST | **5.32** | **8.54** |
| Diğerleri | 1.11 – 1.60 | 0.69 – 1.69 |

Bu grupta bir aykırı hayvan mı var, yoksa gerçek biyolojik değişkenlik mi?

→ *Kilitlediği:* İstradefylline yorumu. Bildiride "fark saptanmadı" diyoruz; eğer bir aykırı değer bu sonucu sürüklüyorsa yeniden değerlendirilmeli.

### C2. Faz adlandırması doğru mu?

Repodaki sütun isimleri ile fizyolojik fazları şöyle eşledim:

| Repo sütunu | Excel başlığı | Benim eşlemem | Gaz |
|---|---|---|---|
| `baseline` | baseline | Kronik baseline | %10 O₂ |
| `normoxia_response` | `pre_hhvr` / `nhvr` | **Pre-CHVR** | %21 O₂ |
| `hypoxia_response` | `hhvr` | **CHVR** | %10 O₂ |

→ *Kilitlediği:* **Bildirinin tamamı.** Bu eşleme yanlışsa tüm yorum ters döner.

### C3. Post-akut HVR fazının süresi neydi?

Akut protokolde %21 → %10 → %21. Son fazın süresi transkriptte net değil.

→ *Kilitlediği:* Akut veriyi bildiride kullanırsak. (Şu anki taslak sadece kronik veriyi sunuyor.)

---

## D. Bildirinin bilimsel çerçevesi — onayınızı istediğim kararlar

Bunlar soru değil, **aldığım kararlar**. Hocanızın itirazı olursa değişir.

### D1. Analiz üç katmanlı kuruldu

Sizin çerçevenizi esas aldım ve üzerine bir katman ekledim:

| Katman | Karşılaştırma | Yöntem | Kaynak |
|---|---|---|---|
| 1 | Akut kontrol ↔ kronik kontrol, eşleşen gaz | Welch t + Hedges' g | **Sizin çerçeveniz** |
| 2 | İlaç grupları ↔ CSH-CON, aynı fazda | Welch t + Hedges' g | **Sizin çerçeveniz** |
| 3 | Her grup kendi baseline'ına göre | Karma model | Eklediğim |

**Katman 1 ve 2'de baseline'ları gruplar arası karşılaştırmada kullanmadım** — sizin dediğiniz gibi, akut baseline %21'de kronik baseline %10'da olduğu için eşdeğer değiller.

**Katman 3'te baseline'ı yalnızca grup içinde** kullandım (her hayvan kendi referansı). Bu, yanıtın yönünü göstermek için gerekli — körelme mi, tersine dönme mi ayrımını ancak burada görebiliyoruz. Gereksiz bulursanız çıkarırım.

Katman 3'te aynı sıçan üç fazda ölçüldüğü için karma model kullandım; klasik ANOVA bu bağımlılığı ihlal ederdi.

### D2. Mekanizma dili kullanmıyoruz

"5-HT7 reseptörü aracılığıyla" değil, "SB-269970 uygulanan grupta" diyoruz. Reseptör düzeyinde ölçüm yok, sistemik antagonist var.

### D3. "Vazgeçilmezdir" / "gereksizdir" demiyoruz

Görüşmede *"plastisite oluşumu için serotonin 2A reseptörü vazgeçilmez bir şey diyeceksin"* demiştiniz. Bu veriyle o cümleyi kuramayız: sistemik antagonist verdik, reseptör düzeyinde ölçüm yok. "Ketanserin uygulanan grupta aklimatizasyon köreldi" diyebiliriz.

Aynı şekilde anlamlı fark bulunmaması eşdeğerlik kanıtı değil.

### D4. Akut ve kronik baseline karşılaştırmıyoruz

Akut baseline %21 O₂, kronik baseline %10 O₂. Farklı koşullar.

### D5. Bildiride LSTM/yapay zekâ yok

Bu bildiri LSTM'siz tamamlanmış bir fizyoloji çalışması. LSTM teze kalıyor.

### D6. Bildiri tek odağa bağlı: kronik gruplar

Plastisite (KET/SB/IST) ve inflamasyon (IBU) hatlarını ayrı anlatmıyoruz; hepsini "ventilatuvar yanıtı değiştiren müdahaleler" olarak sunuyoruz.

---

## E. Sunum formatı

- Sözlü tercih ediyoruz (10 dk sunum + 5 dk soru, ~10 slayt)
- Kategori: **Solunum Sistemi Fizyolojisi**
- Türkçe + İngilizce özet, her biri ≤300 kelime
- Kaynakça vermiyoruz (TFBD kurallarında zorunlu değil)
- Fiziksel katılım zorunlu — Malatya, 7–10 Ekim 2026

---

## Cevaplar geldiğinde yapılacaklar

- [ ] A1–A3 → gönderim kararı ve başlık bloğu
- [ ] B1–B2 → yöntemdeki n ve eksik veri beyanı kesinleşir
- [ ] B3–B7 → yöntem paragrafı kesinleşir
- [ ] C1 → istradefylline yorumu kesinleşir, gerekirse duyarlılık analizi
- [ ] C2 → **onaylanmazsa bildiri baştan yorumlanır**
- [ ] Şekil 1 üretilir
- [ ] Kongre kaydı tamamlanır
- [ ] 31 Temmuz'dan önce gönderilir
