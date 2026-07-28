# Anlatım metni — kendi cümlelerinizle

**Güncelleme:** 28 Temmuz 2026, kalibrasyon sonrası
**Süre:** ~3 dakika

---

## 1. AÇILIŞ — "Ee, ne buldun?"

> "Kronik grup ile akut grubu analiz ettiğimde VAH oluşumunu gördüm. Normokside kronik grup akut gruptan anlamlı olarak yüksek çıktı.
>
> Grup içi analizde ise kontrol ve DMSO normoksiye geçerken ventilasyonu artırıyor, SB, ketanserin ve ibuprofen ise azaltıyor. Yani yanıt ters yöne dönmüş.
>
> Bu değişim tidal hacim üzerinden oluyor, frekansta neredeyse değişiklik yok.
>
> Değişim metabolik olabilir mi diye metabolizmalara baktım ama anlamlı fark yoktu."

**Değişen ne:** Eskiden "dört ilacın da VAH'ı körelttiğini gördüm, DMSO'da anlamlı fark yok" diyordunuz. Artık **üç ilaç** ve **ters dönme** diyorsunuz. İstradefylline çıktı, DMSO artık kontrol tarafında.

---

## 2. YÖNTEM — şekilden önce

> "Yöntemde bir şeyi değiştirdim, önce onu söyleyeyim.
>
> Siz ANOVA demiştiniz ama aynı sıçanı üç fazda ölçüyoruz. ANOVA bunları bağımsız sayıyor, değiller. Sıçanlar birbirinden farklı solunum düzeyine sahip, bu fark ANOVA'da gürültü olarak kabul edilip faz etkisini boğuyor. Karma model her hayvana kendi başlangıç düzeyini veriyor.
>
> Panel A'da ise akut ve kronik farklı hayvanlar, orada Welch kullandım — grupların yayılımları eşit değil.
>
> Çoklu karşılaştırma için Bonferroni yerine Holm kullandım, hemen hemen aynılar ama Holm kademeli çalışıyor. En küçük p'ye en sıkı eşik, sonrakine biraz gevşek. Aynı koruma ama gerçek etkileri kaçırma riski daha düşük.
>
> Bir de p değeri sadece farkın var olup olmadığını söylüyor, fizyolojik olarak ne kadar büyük olduğunu söylemiyor. Onun için Hedges' g kullandım."

---

## 3. PANEL A — VAH kanıtı

> "Sol taraf normoksik koşul, ikisi de %21 oksijende ölçüldü. Akut kontrol 3076, kronik kontrol 3882. %26 fazla, p=0,008, etki büyüklüğü 1,16.
>
> Bu VAH'ın tanımı — uyaran kalktı ama tepki devam ediyor.
>
> Sağ tarafta akut daha yüksek. Akut hayvan hipoksiyi ilk kez gördüğünden ölçülen şey akut refleks. Kronik hayvan için zaten normal ortam. O yüzden VAH'ı hipokside değil normokside arıyoruz."

---

## 4. PANEL B — yanıtın yönü

> "Burada her grup kendi baseline'ıyla kıyaslanıyor, grup içi. Sıfır çizgisinin üstü artış, altı azalma.
>
> Kontrol ve DMSO yukarıda, +%16,7 ve +%26,5.
>
> SB, ketanserin ve ibuprofen aşağıda: −%27,2, −%32,1 ve −%27,7. Hepsi p<0,001.
>
> Yani körelmenin ötesinde bir şey var, yanıt yön değiştirmiş. Sanki hayvan hiç hipokside kalmamış gibi davranıyor."

**Neden grup içi baktığınızı sorarsa:**
> "Mutlak düzeye bakmak yeterli değil. İlaçlı grup düşük demek iki şey olabilir: ya baştan düşüktü öyle kaldı, ya da yüksekti düştü. Baseline'a göre bakınca ikincisi olduğu görülüyor — ketanserin grubu 1335'ten 907'ye inmiş."

---

## 5. KALİBRASYON — sona bırakın

> "Hocam, verdiğiniz katsayıları uyguladım. CON, DMSO, CSH-CON ve CSH-DMSO'ya 2,238 ve 2,167. İstradefyllinin ilk 8 hayvanına faz-özel olanları.
>
> Ama SB, ketanserin ve ibuprofen için katsayı vermediniz, onlar ham ölçekte kaldı. Kontrolü 2,238 ile çarpınca aralarındaki fark yapay olarak büyüdü — ham fark 689'ken görünen fark 2837 oldu, etki büyüklükleri 6'ya çıktı. Bu fizyolojik olarak mümkün değil.
>
> Bu yüzden gruplar arası mutlak düzey karşılaştırmasını bildiriden çıkardım.
>
> **Bu üç grup farklı bir cihazla mı ölçüldü, yoksa onların da katsayısı var mı?**"

**Devamı:**
> "Bir de istradefyllinde katsayı faza göre değişiyor — baseline 2,238 ama nHVR 3,230. Bu, o grubun artışını %16'dan %58'e taşıyor. Kalibrasyon hatası normalde cihaza ait olur, aynı hayvanın 15 dakika arayla ölçülen fazlarında değişmez.
>
> **Bu bir BTPS düzeltmesi olabilir mi? Öyleyse tüm gruplara uygulanması gerekmez mi?**
>
> Bu netleşene kadar istradefylline grubunu bildiriden çıkardım."

---

## 6. İKİNCİ SORU — dil tercihi

> "Siz blant bekliyordunuz. Veri daha güçlüsünü gösteriyor, üç grupta yanıt yön değiştiriyor. Kontrol +%17 artarken ketanserin −%32 azalıyor.
>
> Bunu bildiride nasıl yazalım — 'körelme' mi, 'yanıtın tersine dönmesi' mi?"

---

## Hazır cevaplar

**"Hipokside neden ters?"**
> "Akut hayvanın akut HVR'ı çok güçlü çünkü hiç görmediği bir uyaran. Kronik hayvanda o refleks yerini kalıcı uyuma bırakmış. Zaten VAH'ın kanıtı normokside — orada uyaran yokken farkın sürmesi anlamlı."

**"İstradefylline nerede?"**
> "Faz-özel kalibrasyon var, nHVR katsayısı baseline'ın 1,44 katı. Grubun artışını %16'dan %58'e taşıyor. Katsayının kaynağını netleştirene kadar bulguya almadım."

**"n neden 70?"**
> "Beş grup 12'şer, CSH-DMSO'da 10. O grupta RAT3 ve RAT4'ün verisi boş. Ham Excel'de sayfaları var ama işlenmiş dosyada değerler yok. Bunu size soracaktım."

**"Bu veriler yayımlandı mı?"**
> "Onu da soracaktım — TFBD yayımlanmış çalışmadan bildiri kabul etmiyor. 2025 yayınınızla çakışma var mı?"

**"Mekanizmayı yazdın mı?"**
> "Hayır, bilerek yazmadım. Sistemik antagonist verdik, reseptör düzeyinde ölçüm yok. 'Ketanserin uygulanan grupta yanıt ters döndü' diyorum, '5-HT2A vazgeçilmezdir' demiyorum."

**"V/Q'ya değindin mi?"**
> "Hayır. Perfüzyon ölçmedik, siz de görüşmede söylemiştiniz — sadece ventilasyonla konuşmamız lazım."

**"LSTM nerede?"**
> "Bu bildiri LSTM'siz tamamlanmış bir fizyoloji çalışması. LSTM'nin tahmin edeceği hedefi önce burada tanımlamam gerekiyordu. Ağustos'ta ham zaman serisiyle başlıyorum."

**"ANOVA yeter, niye değiştirdin?"**
> "Ana örüntü ANOVA'yla da aynı çıkıyor hocam. Ama aynı hayvanı üç fazda ölçtüğümüz için fazlar bağımsız değil, ANOVA bunu ihlal ediyor. Hakem sorabilir diye tasarıma uygun olanı seçtim. İsterseniz ANOVA sonuçlarını da ek koyarım."

---

## Söylemeyin

- ❌ "5-HT2A/5-HT7 vazgeçilmezdir" → reseptör ölçümü yok
- ❌ "A2A gereksizdir" → istradefylline zaten değerlendirme dışı
- ❌ "İnflamasyon gereklidir" → belirteç ölçülmedi
- ❌ "V/Q bozuldu" → perfüzyon yok
- ❌ İlaçların birbirine göre sıralaması → ölçekler farklı
- ❌ "Ham veriden yeniden ürettim" → faz özetleri kullanıldı

---

## Sayı kartı

| | Değer |
|---|---|
| VAH: akut → kronik (normoksi) | 3076 → 3882 |
| VAH etki büyüklüğü | g=1,16, p=0,008 |
| Kontrol grup içi | **+%16,7** |
| DMSO grup içi | **+%26,5** |
| SB-269970 | **−%27,2** |
| Ketanserin | **−%32,1** |
| İbuprofen | **−%27,7** |
| Tidal hacim (üç grup) | −%18,6 ila −%22,6 |
| n | akut 12 · kronik 70 |
