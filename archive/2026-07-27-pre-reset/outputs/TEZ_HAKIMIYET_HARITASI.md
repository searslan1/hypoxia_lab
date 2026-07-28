# Tez Hakimiyet Haritası — "Ne Biliyorum, Ne Bilmiyorum, Ne Eksik?"

*Şefika'nın itirafı (15.07.2026): "Sözlü bildirini 10-15 dk anlat deseler,
anlatamayacak durumda hissediyorum. Hocamla konuştuğumda da yapamayacağım.
Şu an ne durumdayım, ne biliyorum, ne bilmiyorum bilmiyorum."*

## ÖNCE TEŞHİS: Bu bir BİLGİ eksiği değil, SAHİPLENME eksiği

Repo taraması gösteriyor:
- ✅ Veri toplandı (96 denek), analiz TAM (60+ CSV), figürler HAZIR (40+ PNG)
- ✅ Analiz raporu detaylı, istatistik sağlam
- ❌ Tez METNİ yok (yazılmamış)
- ❌ Sunum yok
- ❌ **En kritik: Şefika bu çalışmayı "kendi hikayesi" olarak kurgulamamış**

"Anlatamam" hissinin kaynağı: Bu çalışmaya **veri hazırken** girdin, deney tasarımını
sen kurmadın, hikayeyi sen örmedin. Bir şeyi anlatamamak, onu bilmemek değil —
onu **kendi cümlelerinle sahiplenememek**tir. İyi haber: sahiplenme öğrenilebilir
ve hızlıdır, çünkü altyapı (veri+analiz) zaten senin elinde.

## Bir sözlü bildiriyi anlatabilmek için bilmen gereken KATMANLAR
*(Her katmanı 1-5 arası kendine puanla: 1=hiç bilmiyorum, 5=uykumda anlatırım.
Bu, çalışma planımızı senin gerçek durumuna göre kuracak.)*

### KATMAN 1 — BÜYÜK RESİM ("30 saniyede ne yaptın?")
- [ ] Tek cümlede çalışmanı anlatabiliyor musun? ___/5
- [ ] "Neden bu önemli?" sorusuna cevabın var mı? ___/5
- [ ] VAH (ventilatuvar aklimatizasyon) nedir, bir arkadaşına anlatabilir misin? ___/5

### KATMAN 2 — BİYOLOJİ / "NEDEN BU İLAÇLAR?"
- [ ] VAH fizyolojik olarak nasıl gelişir? (kemoreseptör, beyin sapı) ___/5
- [ ] Serotonin neden solunum plastisitesiyle ilgili? ___/5
- [ ] 4 ilacın her biri neyi bloke ediyor, NEDEN seçildi? ___/5
- [ ] "Q yolağı (5-HT2) vs S yolağı (5-HT7, A2A)" ne demek? ___/5
- [ ] İnflamasyon (COX) VAH'a nasıl karışıyor? ___/5

### KATMAN 3 — YÖNTEM / "NASIL ÖLÇTÜN?"
- [ ] Pletismografi nedir, nasıl çalışır? ___/5
- [ ] Neden 8 grup, neden bu tasarım? ___/5
- [ ] Akut vs kronik protokol farkı nedir? (rapordaki kritik ayrım) ___/5
- [ ] "Baseline neden kronik grupta hipokside ölçülüyor?" ___/5

### KATMAN 4 — İSTATİSTİK / "SAYILAR NE DİYOR?"
- [ ] LMM (karma etkili model) nedir, neden ANOVA'dan iyi? ___/5
- [ ] "Grup × Faz interaksiyonu" ne demek, neden önemli? ___/5
- [ ] p=1.14×10⁻¹² neyi gösteriyor, kendi cümlenle? ___/5
- [ ] VAH_Evidence oranı (1.18, 0.69...) nasıl hesaplandı, ne demek? ___/5
- [ ] Bir figürü (ör. twoway_interaction_chronic_MVb) gösterip yorumlayabilir misin? ___/5

### KATMAN 5 — TARTIŞMA / "NE ANLAMA GELİYOR?"
- [ ] Ana bulgun bir cümlede ne? ___/5
- [ ] A2A çelişkisi (Moya & Powell ile) — bunu savunabilir misin? ___/5
- [ ] 5-HT7'nin ilk kez incelenmesi neden değerli? ___/5
- [ ] "İndüksiyon vs idame" ayrımı — bu ne demek? ___/5
- [ ] Sınırlılıkların ne? (eksik veri, model, doz) ___/5

### KATMAN 6 — SORU-CEVAP DAYANIKLILIĞI
- [ ] Jüri "neden istradefilin işe yaramadı?" derse ne dersin? ___/5
- [ ] "K-Means neden yaptın?" derse? ___/5
- [ ] Bilmediğin bir soru gelirse ne yaparsın? (bunun da bir tekniği var) ___/5

## NASIL ÇALIŞACAĞIZ (Şefika puanları verince netleşecek)

Plan: Her katmanı Claude ile **sohbet ederek** öğren — ben sorarım, sen
cevaplarsın, boşlukları birlikte doldururuz. Sonra sen bana "hocama anlatır gibi"
anlatırsın, ben jüri gibi soru sorarım (prova). Bu, ezber değil SAHİPLENME
kurar — çünkü kendi cümlelerinle kurduğun şeyi unutmazsın.

**Sıra (öneri):**
1. Katman 1 (büyük resim) — en önce, çünkü çatı bu. 1 oturum.
2. Katman 5 (tartışma) — çünkü seni heyecanlandıran yer + "farkı ne" burada.
3. Katman 2-3-4 (biyoloji/yöntem/istatistik) — detay, ihtiyaca göre.
4. Katman 6 (prova + soru-cevap) — en son, hepsi oturunca.

**Zamanlama:** Kongre sunumu EKİM'de. Özet 31 Temmuz'da gidiyor. Yani sunumu
anlatabilme çalışması ACELE DEĞİL — Ağustos/Eylül'e yayılabilir. Ama hocayla
görüşme yakın; en azından Katman 1 + 5'i hocadan önce oturtmak iyi olur.

## İlk adım
Şefika yukarıdaki puanları (kabaca, içinden bile) verir → Claude en zayıf
katmandan başlayan somut bir öğrenme oturumu kurar. Puan vermek istemezse:
Katman 1'den başlarız, konuşa konuşa nerede zorlandığın kendiliğinden çıkar.
