# Bildiri durumu — kapatıldı

**Karar tarihi:** 31 Temmuz 2026
**Karar:** TFBD 2026 özeti **gönderilmedi**.

---

## Neden

Danışman, bildirinin bu hâliyle gönderilmemesini uygun gördü. Kalibrasyon kaydına
bakmak son tarihe yetişmeyeceği için beklemek tercih edildi.

Bildiri metni ve şekil hazır durumda; veri sorunu çözülürse yeniden değerlendirilebilir.

---

## Neyin çözülmesi gerekiyor

Analiz, veri düzeltilmeden ileri gidemez. Sırayla:

### 1. Kalibrasyon kaydı (laboratuvarda)

Yazılım: FinePointe (veya Biosystems XA — hangisi kullanıldığı teyit edilmeli).

Aranacaklar:
- Filtre değişimi **öncesi ve sonrası** kalibrasyon değerleri
- Kalibrasyon **kaç noktalı**? (0,2 / 0,5 / 1,0 ml gibi birden çok hacim mi?)
- Grupların **ölçüm tarihleri**

**Kritik:** Çok noktalıysa filtrenin etkisinin doğrusal olup olmadığı test edilebilir.
Doğrusalsa gruplar arası karşılaştırma kurtarılabilir.

### 2. Sıcaklık/nem sensörü

`ZAMANA BAĞLI WBP ÖLÇÜMLERİ-1` dosyalarında tespit edildi:

| Grup | Tc (kabin) | RH (nem) |
|---|---|---|
| CSH-CON | 25,8 ± 0,62 | 68,6 ± 3,5 |
| CSH-DMSO | 21,7 ± 0,50 | 56,8 ± 2,8 |
| CSH-IBU | 25,6 ± 0,17 | 49,9 ± 22,2 |
| CSH-SB | 27,8 ± 0,21 | 76,4 ± 5,9 |
| **CSH-IST** | **25,00 · SD=0** | **30,00 · SD=0** |
| **CSH-KET** | **25,00 · SD=0** | **30,00 · SD=0** |

İki grupta sensör okumamış, yazılım varsayılan değer kullanmış. Drorbaugh–Fenn bu
değerleri tidal hacim hesabında kullandığı için o gruplarda hacim hatalı olabilir.

Sorulacak: sensör o dönemde arızalı mıydı, yoksa manuel giriş mi yapıldı?

### 3. Protokol teyidi

Grant'e göre akut bazalde FICO₂ %0,3, kronik fazlarda %3. Bu doğruysa akut ve
kronik protokoller **farklı uyaranla** test edilmiş demektir ve aralarında
karşılaştırma yapılamaz. Danışmanla teyit edilmeli.

---

## Elde kalanlar

Bildiri gönderilmedi ama bunlar kaldı:

| | |
|---|---|
| **Temiz analiz hattı** | `src/build_from_raw.py` — ham veriden başlar, katsayılar tek yerde tanımlı |
| **Kalibrasyon kanıt dosyası** | [KALIBRASYON_NOTU.md](KALIBRASYON_NOTU.md) — üç bağımsız kanıtla belgelenmiş |
| **Protokol karşılaştırması** | [PROTOKOL.md](PROTOKOL.md) — Grant / transkript / repo |
| **Hazır bildiri metni** | Veri düzelirse yeniden kullanılabilir |
| **Doğrulanmış bulgu** | 69 hayvanın 64'ünde normoksik geçişte azalma (kalibrasyondan bağımsız) |

---

## Sonraki hedefler

- **Ekim 2026 kongresi** — veri düzelirse sunum veya poster
- **Tez** — çerçeve kalibrasyon sonucuna göre kararlaştırılacak
- Alternatif: veri sorunu çözülemezse tez yönü yeniden değerlendirilir

---

## Bir sonraki oturuma not

Kalibrasyon kaydı bulunduğunda:

1. `src/build_from_raw.py` içindeki `_FLAT` sözlüğünü gerçek katsayılarla güncelle
2. Doğrusallık testini çalıştır (çok noktalı kayıt varsa)
3. Doğrusalsa gruplar arası karşılaştırma açılır — ilaç etkileri yeniden test edilir

Mevcut katsayılar (2,238 / 2,167) **tahmindir** — IST grubunun ilk 8 / son 4
oranından türetilmiştir, gerçek kalibrasyon kaydından değil.
