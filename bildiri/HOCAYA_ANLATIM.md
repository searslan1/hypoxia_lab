# Hocama anlatım — sade metin

**29 Temmuz 2026**

---

## 1. Veride bir sorun buldum

Ölçümler iki farklı cihaz durumunda alınmış.

Önce CON, DMSO, CSH-CON, CSH-DMSO ölçülmüş. Sonra istradefylline grubunun ilk 8 hayvanı. Ardından **filtre tıkanmış, temizlenmiş, cihaz yeniden kalibre edilmiş.** İstradefyllinin son 4 hayvanı ve SB, ketanserin, ibuprofen bundan sonra ölçülmüş.

---

## 2. Bu sorunun ne kadar büyük olduğunu ölçebiliyoruz

İstradefylline grubu tam sınırda kaldığı için bize bir test imkânı veriyor: **aynı ilaç, aynı protokol, sadece cihaz durumu farklı.**

| İstradefylline | Hipoksik yanıt |
|---|---|
| İlk 8 hayvan (tıkalı filtre) | **+%21** |
| Son 4 hayvan (temiz filtre) | **−%4** |

Aralarında **25 puan** fark var (p=0,014). Aynı ilacı almış hayvanlar.

Şimdi bunu ilaç etkisiyle karşılaştıralım:

| | Hipoksik yanıt |
|---|---|
| Kontrol (tıkalı filtre) | +%16 |
| Ketanserin (temiz filtre) | +%46 |

Fark **29 puan**.

**Cihaz durumu 25 puan, ilaç etkisi 29 puan.** Aynı büyüklükte. Hangisinin sonucu yarattığını ayıramıyoruz.

---

## 3. Katsayı düzeltmesi bunu çözmüyor

Verdiğiniz katsayıları uyguladım ama bir sorun var: katsayılar faza göre değişiyor (bazal 2,238 · nHVR 3,230 · hHVR 2,594).

Kalibrasyon düzeltmesi sayıların **büyüklüğünü** değiştirir, **yönünü** değiştirmez. Faza göre farklı katsayı uygulanınca:

| | Bazal | Pre-CHVR | Yön |
|---|---|---|---|
| Ham veri | 664 | 537 | **azalma** |
| Katsayılı | 1486 | 1735 | **artış** |

Yön ters dönüyor.

Ayrıca filtre etkisi doğrusal değil — solunum frekansı da kaymış (1,00 → 1,20). Frekans nefes sayımıdır, hacim kalibrasyonundan etkilenmemesi gerekirdi. Yani filtre sinyalin kendisini bozmuş; tek katsayıyla düzeltilemiyor.

---

## 4. Bu yüzden bildiride ilaç karşılaştırması yok

Yapamıyorum. Yaparsam, bulduğum farkın ilaçtan mı cihazdan mı geldiğini savunamam.

Akut grubu da alamıyorum: Grant'e göre akut bazalde CO₂ %0,3, kronik fazlarda %3. Akut hayvan hipoksiye geçerken CO₂ de artıyor. İki grup farklı uyaranla test edilmiş.

---

## 5. Alabildiğim tek bulgu

Her hayvanın **kendi bazaline göre** yüzde değişimi. Bu ölçüt cihaz kazancından bağımsız — aynı katsayı hem paya hem paydaya uygulanır, oran değişmez.

> **Kronik hipoksiden normoksiye geçişte ventilasyon 69 hayvanın 64'ünde azaldı** (ortalama −%20,4; p<0,001).

Ve önemli olan şu: bu örüntü **her iki cihaz durumunda da aynı yönde**. Tıkalı filtreyle ölçülenlerde de, temizle ölçülenlerde de azalma var.

| Grup | Değişim | Ölçüm oturumu |
|---|---|---|
| Kontrol | −%18,2 | önce |
| DMSO | −%12,0 | önce |
| İstradefylline | −%5,6 | karışık |
| SB-269970 | −%26,3 | sonra |
| Ketanserin | −%31,4 | sonra |
| İbuprofen | −%28,2 | sonra |

Bu, klasik VAH beklentisinin tersi. Özette bunu **bir soru olarak** sunuyorum, açıklama iddia etmiyorum.

---

## Şekli nasıl anlatacağım

*(SEKIL_1.png — görüşmede bunu açın)*

**Önce eksende ne olduğunu söyleyin:**

> "Hocam, buradaki her çubuk bir grup. Yukarı doğru olsaydı ventilasyon artıyor demekti, aşağı doğru azalıyor demek. Sıfır çizgisi ortada."

**Sonra ana örüntüyü gösterin:**

> "Altı grubun altısı da sıfırın altında. Yani normoksiye çıkınca hepsinde ventilasyon azalmış."

**Sonra noktaları gösterin:**

> "Çubukların üstündeki küçük noktalar tek tek hayvanlar. Ortalamayı değil, her hayvanı gösterdim ki dağılım da görünsün. 69 hayvanın 64'ü sıfırın altında."

**En kritik kısım — renkler:**

> "Renkler ölçüm oturumunu gösteriyor. **Gri olanlar filtre değişiminden önce** ölçüldü, **mavi olanlar sonra**. Mor olan istradefylline, o karışık — hem önce hem sonra.
>
> Buradaki önemli nokta şu: **gri de mavi de aynı yönde.** Yani bu azalma cihaz durumundan gelmiyor. Hangi oturumda ölçülürse ölçülsün aynı sonuç çıkıyor."

**Sonra sınırı belirtin:**

> "Ama dikkat: çubukların **derinliği** farklı — mavi olanlar daha derin görünüyor. Bunu yorumlamıyorum, çünkü tam da az önce anlattığım cihaz sorunu buraya giriyor. Sadece yönün ortak olduğunu söylüyorum."

**Kapanış:**

> "Yani şekilde iddia ettiğim tek şey: hepsi aşağı gidiyor. Ne kadar aşağı gittikleri arasındaki farkı iddia etmiyorum."

---

## 6. Kararınıza bırakıyorum

Bildiriye yetişmesi için elimdeki tek şey bu. Bunu gönderebiliriz — iddiası dar ama savunulabilir, ve sunumda da aynı sınırı korurum.

**Uygun görmezseniz hiç göndermeyelim.** Savunamayacağım bir bildiri göndermektense göndermemeyi tercih ederim.

---

## 7. Tez için sonraki adım

Laboratuvara gidince kalibrasyon kaydına bakacağım:

- Filtre değişimi öncesi ve sonrası kalibrasyon değerleri
- Kalibrasyon çok noktalı mı yapılıyor (0,2 / 0,5 / 1,0 ml gibi)?
- Grupların ölçüm tarihleri

Kayıt çok noktalıysa filtrenin etkisinin doğrusal olup olmadığını test edebilirim. Doğrusalsa gruplar arası karşılaştırma kurtarılabilir ve tez için ilaç etkilerini kullanabiliriz.

Tez çerçevesini o zaman birlikte kararlaştıralım.

---

## Sizden öğrenmem gerekenler

1. Bu verilerin herhangi bir kısmı daha önce yayımlandı mı? (TFBD yayımlanmış çalışmadan bildiri kabul etmiyor)
2. Etik kurul onay numarası ve proje desteği bilgisi
3. Yazar sırası ve kurumlar
4. Grant'teki CO₂ değerleri doğru mu — akut bazalde %0,3, kronik fazlarda %3?
5. Grupların ölçüm tarihleri (benim çıkardığım sıra doğru mu?)
