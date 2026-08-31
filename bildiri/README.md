# Kongre bildirisi — TFBD 2026

**Kongre:** 7–10 Ekim 2026, Malatya
**Özet son tarihi:** 31 Temmuz 2026
**Kategori:** Solunum Sistemi Fizyolojisi
**Durum:** Gönderime hazır — 🟡 alanlar danışman onayı bekliyor

---

## Çerçeve — neden böyle yazıldı

Veride bir ölçüm-durumu sorunu var: ölçümlerin bir kısmı filtre tıkanması öncesinde,
bir kısmı sonrasında alınmış. **Cihaz durumu, aranan ilaç etkisiyle aynı büyüklükte
fark üretiyor** (25 puan vs 29 puan). Kanıtlar: [KALIBRASYON_NOTU.md](KALIBRASYON_NOTU.md)

Bu nedenle özet **gruplar arası farmakolojik iddia içermiyor**. Yalnızca her iki cihaz
durumunda da aynı yönde gözlenen, kalibrasyondan bağımsız bir örüntüyü bildiriyor ve
soruyu açık bırakıyor.

**Kabul edilirse sunumda aynı sınır korunur.** Sunum, bulguyu ve devam eden doğrulama
çalışmasını birlikte anlatır.

---

## Bildirilen bulgu

> Kronik hipoksiden normoksiye geçişte dakika ventilasyonu **69 hayvanın 64'ünde azaldı**
> (ortalama −%20,4; p<0,001). Örüntü altı grupta da aynı yönde ve iki farklı ölçüm
> oturumunda da tutarlı.

Bu, klasik ventilatuvar aklimatizasyon beklentisinin **tersi**. Özet bunu bir soru
olarak sunuyor, açıklama iddia etmiyor.

### Neden bu bulgu kalibrasyondan bağımsız?

Ölçüt: her hayvanın **kendi bazaline göre yüzde değişimi**. Cihaz kazancı ne olursa
olsun, aynı katsayı hem paya hem paydaya uygulanır ve oran değişmez.

Doğrulama: örüntü hem tıkalı hem temiz filtre oturumlarında aynı yönde.

---

## Dosyalar

| Dosya | İçerik |
|---|---|
| **[HOCAYA_ANLATIM.md](HOCAYA_ANLATIM.md)** | **Danışmana anlatım — sade dil, görüşmede bunu kullanın** |
| [OZET_TR.md](OZET_TR.md) | Türkçe özet, 232/300 kelime |
| [ABSTRACT_EN.md](ABSTRACT_EN.md) | İngilizce özet |
| [SEKIL_1.png](SEKIL_1.png) | Grup bazında % değişim, bireysel hayvanlar + oturum rengi |
| [make_figure.py](make_figure.py) | Şekli yeniden üretir |
| [KALIBRASYON_NOTU.md](KALIBRASYON_NOTU.md) | Ölçüm sorununun kanıt dosyası |
| [PROTOKOL.md](PROTOKOL.md) | Grant / transkript / repo karşılaştırması |
| [DANISMAN_SORULARI.md](DANISMAN_SORULARI.md) | Açık sorular |

---

## Gönderimden önce

- [ ] Etik kurul onay numarası
- [ ] Yazar sırası ve kurumlar
- [ ] Proje desteği bilgisi
- [ ] **Bu verilerin daha önce yayımlanmadığının teyidi** (TFBD kuralı)
- [ ] Kongre kaydı (sunacak yazar için zorunlu)

---

## Danışmana anlatım

> "Hocam, gruplar arası ilaç karşılaştırmasını bu veriyle yapamıyorum — ölçümlerin
> bir kısmı filtre değişiminden önce, bir kısmı sonra alınmış ve cihaz durumu ilaç
> etkisi kadar fark üretiyor. İstradefylline grubunda bunu doğrudan görebiliyoruz:
> ilk 8 hayvan +%21, son 4 hayvan −%3,9, aradaki fark 25 puan. Ketanserin ile kontrol
> arasındaki fark ise 29 puan.
>
> Bu yüzden özeti, her iki durumda da aynı yönde çıkan tek bulgu üzerine kurdum:
> normoksiye geçişte ventilasyon 69 hayvanın 64'ünde azalıyor. Bunu bir soru olarak
> sunuyorum, açıklama iddia etmiyorum. Kalibrasyon kaydına bakınca tez için tekrar
> değerlendiririz."

---

## Sonraki adım (tez için)

Laboratuvarda kalibrasyon kaydına bakılacak:

1. Filtre değişimi öncesi ve sonrası kalibrasyon değerleri
2. Çok noktalı mı (0,2 / 0,5 / 1,0 ml)? → doğrusallık test edilebilir
3. Grupların ölçüm tarihleri

Kayıt çok noktalıysa gruplar arası karşılaştırma kurtarılabilir.

---

## Yeniden üretim

```bash
.venv/bin/python -m src.build_from_raw     # ham veriden analiz seti
.venv/bin/python bildiri/make_figure.py    # Şekil 1
```
