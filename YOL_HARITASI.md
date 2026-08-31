# Tezden Kliniğe Yol Haritası

Bu belge projenin çalışma sırasını ve karar kapılarını tanımlar. Ana bilimsel yön için [VIZYON.md](VIZYON.md) esas alınır.

## Ana rota

**Kongre: LSTM öncesi fizyolojik kanıt → Tez: erken yanıttan geç yanıtın tahmini → Klinik çeviri: insanlarda doğrulama → Ürünleşme: klinik fayda sağlayan araç ve gerekirse şirket**

Bu üç aşama birbirinden kopuk projeler değildir:

- Kongre analizi, LSTM'nin tahmin edeceği fizyolojik hedefi güvenilir biçimde tanımlar.
- LSTM, erken zaman serisinin geç yanıt hakkında ek öngörü taşıyıp taşımadığını sınar.
- Klinik program, yalnızca model performansına değil; sinyalin fizyolojik açıklanabilirliğine, insanda ölçülebilirliğine ve klinik yarar olasılığına göre şekillenir.

---

## Aşama 0 — Veri ve protokolün kilitlenmesi

**Amaç:** Yanlış ayrıştırılmış veya yanlış fazlandırılmış veri üzerinde sonuç üretmemek.

### Yapılacaklar

- Gerçekte uygulanan deney protokolünü ve gaz geçiş zamanlarını danışmanla doğrulamak.
- Her grubun hayvan sayısını, dışlamaları ve eksik kayıtları açıklamak.
- Ham WBP dosyalarındaki negatif metin zamanları ile pozitif Excel zamanlarını birlikte doğru okuyan ayrıştırıcıyı doğrulamak.
- Her sıçan için zaman ekseni, gaz geçişleri ve temel kanalları görsel kalite kontrolden geçirmek.
- Ham zaman serilerinden hesaplanan faz özetlerini eski Excel özetleriyle karşılaştırmak.
- Verilerin veya alt grupların daha önce yayımlanıp yayımlanmadığını doğrulamak.
- Bir veri sözlüğü ve dışlama günlüğü oluşturmak.

### Tamamlanma ölçütü

Her sıçanın hangi gruba ait olduğu, hangi fazlarda ölçüldüğü, analizde neden bulunduğu/dışlandığı ve zaman ekseninin doğru okunduğu yeniden üretilebilir biçimde gösterilebilmelidir.

### Kalibrasyon — kapandı (31 Ağustos 2026)

Cihaz kalibrasyon kaydının **bulunamayacağı ve gerekli görülmediği** danışman tarafından bildirilmiştir. `_PI` katsayıları kalıcı olarak türetilmiş değerlerdir. Bu aşamanın "kalibrasyon kaydını bul" maddesi olumsuz kapanmıştır; yerine geçen kural:

- Düzeltme uygulanan kanallar (`MVb`, `TVb`) ile uygulanmayan kanallar (`f`, `VCO2`) her sonuçta ayırt edilir.
- Gruplar arası **mutlak hacim** karşılaştırması ana iddia olarak kullanılmaz.
- Birincil sonuçlar katsayılı ve katsayısız olarak, duyarlılık analiziyle birlikte raporlanır.

Ayrıntı: [VIZYON.md](VIZYON.md) § Kanal ayrımı.

### Karar kapısı

Bu aşama tamamlanmadan kongre sonucu, LSTM veri penceresi veya klinik yorum kesinleştirilmez.

---

## Aşama 1 — LSTM öncesi fizyolojik temel ve ilk çıktı olarak kongre

Bu aşama yalnızca kongre hazırlığı değildir; hem kongre analizinin hem de tezde kullanılacak LSTM hedefinin ortak fizyolojik temelidir. Ayrıntılı çalışma paketleri [LSTM_ONCESI_HAZIRLIK.md](LSTM_ONCESI_HAZIRLIK.md) belgesinde tanımlanmıştır.

**Yakın çıktı:** 7–10 Ekim 2026 TFBD Kongresi için fizyolojik olarak sınırlı ve savunulabilir bir sözlü bildiri.

**Özet son tarihi:** 31 Temmuz 2026.

### Ana soru

Kronik hipoksi sonrası normoksi/yeniden hipoksi geçişinde dakika ventilasyonu nasıl değişmektedir; KET, SB, IST ve IBU müdahaleleri bu değişimi kontrol grubuna göre nasıl etkilemektedir; **ve bu etki hangi kanaldan geçmektedir — ritim (`f`) mi, amplitüd (`TVb`) mi?**

### Analiz hiyerarşisi

1. **Birincil sonuç:** dakika ventilasyonu (`MVb`)
2. **Taşıyıcı bulgu — kanal ayrımı:** solunum frekansı (`f`) ve tidal hacim (`TVb`), ajan ajan ayrı raporlanır. `f` kalibrasyon düzeltmesinden etkilenmemiş temiz kanaldır ve ritim üretecine en yakın çıktıdır; `TVb` düzeltilmiş kanaldır.
3. **Destekleyici değişken:** `VCO2` — temiz kanal; metabolik talep sabitken ventilasyon değişiyorsa değişim santraldir.
4. **İkincil zaman dinamiği:** erken eğim, tepe/dip, kararlılaşma veya toparlanma süresi, geç dönem ortalaması ve AUC. Kazanç (yanıtın büyüklüğü) ile kinetik (yanıtın kurulma hızı) ayrı raporlanır.

### İstatistik

- Bağımsız deney birimi sıçandır.
- Faz özetlerinde sıçan içi tekrarlı ölçümü koruyan karma model kullanılır.
- Grup × faz etkileşimi ve önceden belirlenmiş kontrastlar raporlanır.
- Etki büyüklüğü ve güven aralığı, p-değerinin yanında gösterilir.
- Çoklu karşılaştırmalar düzeltilir.
- Zaman dinamiği analizi ancak Aşama 0 doğrulamasından sonra ana bulguya alınır.
- PCA, kümeleme ve LSTM kongre anlatısının merkezinde yer almaz.

### Kongre çıktısı

- Bir fizyolojik soru
- Bir deneysel düzen
- İki veya üç ana bulgu (kanal ayrımı bunlardan biridir)
- Sınırlı bir fizyolojik yorum
- Açık yöntem ve sınırlılık beyanı
- 10 dakikalık, yaklaşık 10 slaytlık sözlü sunum

### Başarı ölçütü

Çalışma, yapay zekâ iddiasına ihtiyaç duymadan fizyolojik olarak anlaşılır, istatistiksel olarak savunulabilir ve tekrar üretilebilir olmalıdır.

---

## Aşama 2 — Tez: LSTM ve zaman serisi modellemesi

### Ana tahmin sorusu

Bir sıçanın gaz geçişinden sonraki erken dönem çok değişkenli solunum örüntüsü, görülmemiş bir sıçanın geç dönem kararlı `MVb` yanıtını tahmin edebilir mi?

### Hedefin önceden tanımlanması

- Erken gözlem penceresi/pencereleri fizyolojik gerekçeyle belirlenir.
- Geç dönem hedef penceresi Aşama 1'deki kararlılaşma bulgularına göre tanımlanır.
- Birincil hedef sürekli bir değer olur: geç dönem ortalama veya kararlı `MVb`.
- **Kanal sorusu tahmin tarafında da sorulur:** erken *frekans* örüntüsü ile erken *hacim* örüntüsünün öngörü katkısı ayrı ayrı değerlendirilir. Erken ritim örüntüsü geç yanıtı öngörüyorsa, bu ritim üretecinin erken durumunun sonraki adaptasyonu bilgilendirdiği anlamına gelir — çıktı düzeyinde, devre iddiası olmadan.
- Fenotip sınıflandırması zorunlu değildir.

### Model sırası

1. Naif tahmin: erken ortalama veya son gözlemi sürdürme
2. Doğrusal/ridge model
3. Uygun bir ağaç tabanlı model
4. Küçük ve düzenlileştirilmiş LSTM

LSTM yalnızca daha basit modellerle aynı veri bölmeleri üzerinde karşılaştırılır. “Derin öğrenme kullanıldı” tek başına başarı sayılmaz.

### Doğrulama kuralları

- Eğitim/doğrulama/test ayrımı sıçan düzeyinde yapılır.
- Aynı sıçana ait örtüşen pencereler farklı bölümlere düşmez.
- Ön işleme yalnızca eğitim verisinde öğrenilir.
- Model seçimi iç doğrulamada, nihai performans kilitli testte değerlendirilir.
- MAE/RMSE yanında kalibrasyon, hata dağılımı ve grup bazlı performans incelenir.
- Belirsizlik ve başarısız tahmin örnekleri raporlanır.
- Modelin hangi erken değişken/zaman bölümlerine dayandığı fizyolojik olarak sorgulanır.

### Tez çıktısı

- Temizlenmiş ve izlenebilir WBP zaman serisi veri seti
- Tekrar üretilebilir modelleme hattı
- Basit modeller ile LSTM'nin adil karşılaştırması
- Erken dönemden geç yanıt tahmininin mümkün olup olmadığına dair dürüst sonuç
- Klinik doğrulamaya taşınabilecek ya da taşınamayacak aday sinyalin tanımı

---

## Aşama 3 — LSTM sonrası karar kapısı

Klinik yön yalnızca LSTM'nin başarılı veya başarısız olmasına göre belirlenmez. Üç boyut birlikte değerlendirilir:

1. **Öngörü değeri:** Erken veri, basit referansın ötesinde geç yanıtı güvenilir biçimde tahmin ediyor mu?
2. **Fizyolojik güvenilirlik:** Modelin dayandığı sinyal tekrarlanabilir, açıklanabilir ve müdahalelerle ilişkili mi?
3. **İnsan karşılığı:** Aynı veya eşdeğer sinyal insanda güvenli, uygulanabilir ve yeterince sık ölçülebilir mi?

### Olası yollar

#### Yol A — LSTM belirgin ve güvenilir üstünlük sağlarsa

- Aday erken imza ve gerekli ölçüm penceresi kilitlenir.
- Haricî hayvan kohortunda ileriye dönük doğrulama yapılır.
- İnsanlarda ölçülebilecek değişken eşlemesi hazırlanır.
- Gözlemsel insan pilot çalışmasına geçilir.

#### Yol B — Basit model LSTM kadar iyi veya daha iyiyse

- Basit ve açıklanabilir model tercih edilir.
- Klinik çeviri devam eder; LSTM kullanılmaması başarısızlık sayılmaz.
- Daha az değişken ve daha kısa ölçümle uygulanabilir bir risk/uyum göstergesi geliştirilir.

#### Yol C — Hiçbir model güvenilir tahmin üretmezse

- Negatif sonuç raporlanır.
- Hedef pencere, sinyal kalitesi, örneklem büyüklüğü ve ölçülen değişkenler sorgulanır.
- Çalışma tahmin iddiasından mekanizma/zaman dinamiği tanımına geri konumlanır.
- Yeni veri veya bağımsız biyolojik belirteç gereksinimi belirlenmeden klinik modele geçilmez.

#### Yol D — Tahmin var fakat insanda ölçülebilir karşılığı yoksa

- Doğrudan klinik ürün iddiası durdurulur.
- Sinyal mekanistik araştırma hedefi olarak korunur.
- İnsanda ölçülebilir bir vekil değişken bulunması için köprü çalışma tasarlanır.

---

## Aşama 4 — Preklinik sağlamlaştırma

**Amaç:** Tek bir geriye dönük veri setindeki bulgunun genellenebilir olduğunu göstermek.

### Kilometre taşları

- Körlenmiş ve önceden yazılmış analiz planı
- Bağımsız/ileri tarihli hayvan kohortunda doğrulama
- Farklı gün, operatör ve mümkünse laboratuvarda tekrarlanabilirlik
- Cinsiyet gibi biyolojik değişkenlerin değerlendirilmesi
- Cihaz ve ölçüm koşullarına duyarlılık analizi
- Aday sinyal ile ilgili mekanistik ölçümlerin eşleştirilmesi
- Gerekli en kısa kayıt süresi ve en küçük değişken setinin belirlenmesi

### Geçiş ölçütü

Aday sinyalin yönü, hata sınırları ve başarısız olduğu koşullar bağımsız veride gösterilmelidir.

---

## Aşama 5 — İnsan karşılığının tasarlanması

**Amaç:** Hayvan bulgusunu kopyalamak değil, aynı fizyolojik hipotezin insanda ölçülebilir karşılığını kurmak.

### Tanımlanacaklar

- Kullanım senaryosu: risk öngörüsü, erken uyum takibi veya tedavi/izlem desteği
- Hedef popülasyon: örneğin kontrollü hipoksiye maruz sağlıklı gönüllüler veya ilgili klinik grup
- Ölçülebilir girdiler: ventilasyon, solunum frekansı, tidal hacim veya geçerli vekilleri, SpO2 ve gerekli klinik değişkenler
- Referans sonuç: hipoksi toleransı/uyumu için klinik olarak anlamlı ve önceden tanımlanmış sonlanım
- Ölçüm zamanı ve takip süresi
- Etik, güvenlik, cihaz ve veri yönetişimi gereksinimleri

### İlk insan çalışması

İlk adım tedavi öneren bir çalışma değil, küçük ve ileriye dönük bir fizibilite/gözlemsel doğrulama çalışmasıdır. Önce sinyalin insanda ölçülebilirliği, tekrarlanabilirliği ve klinik sonlanımla ilişkisi sınanır.

---

## Aşama 6 — Klinik doğrulama ve gerçek dünya etkisi

### Kilometre taşları

1. Tek merkezli pilot insan çalışması
2. Önceden kayıtlı bağımsız doğrulama
3. Çok merkezli ve farklı popülasyonlarda dış doğrulama
4. Mevcut klinik değerlendirmeye ek yararın gösterilmesi
5. Prospektif klinik yarar/etki çalışması
6. Kullanılabilirlik, iş akışı, maliyet ve sağlık eşitliği değerlendirmesi
7. Gerekliyse düzenleyici süreç, yazılım kalite sistemi ve sürekli performans izlemi

Bir model ancak doğruluğunun yanı sıra mevcut bakımdan daha yararlı, güvenli ve uygulanabilir olduğu gösterildiğinde gerçek klinik katkıya dönüşür.

---

## Aşama 7 — Ürünleşme ve şirketleşme

Şirket kurmak başlı başına bilimsel başarı ölçütü değildir. Şirketleşme; doğrulanmış bir klinik ihtiyacın, güvenilir bir çözümün ve sürdürülebilir bir uygulama yolunun birlikte bulunması hâlinde gündeme gelir.

### Önce ürün tezi

Aşağıdaki cümle kanıtla doldurulmadan ürün geliştirmeye geçilmez:

> **[Belirli kullanıcı]**, **[belirli klinik durumda]**, **[belirli kararı]** bugün yeterince iyi veremiyor; geliştirdiğimiz sistem **[ölçülebilir girdilerden]** yararlanarak bu kararı **[ölçülebilir klinik/operasyonel fayda]** sağlayacak biçimde destekliyor.

Olası ürün biçimi başlangıçta açık tutulur:

- Hipoksiye uyum/risk değerlendirme yazılımı
- Mevcut solunum veya pulse oksimetre cihazlarına ek karar destek modülü
- Araştırma amaçlı zaman serisi analiz platformu
- Klinik izlem için erken uyarı sistemi

Ürün biçimi LSTM'nin varlığına göre değil, kullanıcı ihtiyacı ve doğrulanmış sinyale göre seçilir.

### Ürün kilometre taşları

1. Klinik problem ve kullanıcı keşfi: hekim, araştırmacı, hasta ve kurum görüşmeleri
2. Kullanım senaryosu ve hedef ürün profilinin yazılması
3. Fikri mülkiyet ve yayınlama stratejisinin, açıklama yapılmadan önce değerlendirilmesi
4. Araştırma prototipi ve teknik fizibilite
5. İnsan verisinde analitik ve klinik doğrulama
6. Klinik iş akışına entegre kullanılabilir prototip
7. Sağlık ekonomisi, ödeme yapan taraf ve satın alma gerekçesi
8. Tıbbi cihaz yazılımı olup olmadığına göre düzenleyici sınıflandırma ve kalite sistemi
9. Veri güvenliği, mahremiyet, siber güvenlik ve model izleme planı
10. Pilot müşteri/klinik ortaklık ve ölçülebilir gerçek dünya etkisi
11. Uygun şirketleşme, ekip, finansman ve pazara giriş kararı

### Şirketleşme karar kapısı

Şirketleşme ancak şu soruların çoğuna kanıtla “evet” denebildiğinde değerlendirilir:

- Önemli ve yeterince sık görülen bir problem var mı?
- Çözüm mevcut uygulamaya göre anlamlı ek fayda sağlıyor mu?
- Gerekli veriler gerçek klinik ortamda güvenilir biçimde toplanabiliyor mu?
- Model farklı merkez ve popülasyonlarda çalışıyor mu?
- Hekim veya başka bir kullanıcı çıktıya göre eyleme geçebiliyor mu?
- Güvenlik, etik ve düzenleyici riskler yönetilebilir mi?
- Bir kurum ya da kullanıcı bu çözümü benimsemeye ve finanse etmeye istekli mi?

Yanıt henüz “hayır” ise bu başarısızlık değildir; eksik kanıtın hangi araştırma veya ürün deneyiyle üretileceğini gösterir.

### Bilim ile şirket arasındaki güvenlik duvarı

- Ticari hedef, sonuçların seçilmesine veya abartılmasına neden olmaz.
- Negatif sonuçlar ve modelin çalışmadığı koşullar saklanmaz.
- Klinik karar desteği, prospektif yarar gösterilmeden otonom karar aracı olarak sunulmaz.
- Akademik etik, hayvan/insan araştırma etiği, veri sahipliği ve çıkar çatışması kuralları korunur.

---

## Proje yönetimi ilkeleri

- Her aşama bir öncekinin doğrulanmış çıktısına dayanır.
- Sonuç istenen yönde çıkmadığında soru değiştirilerek başarı üretilmez.
- Kongre için acele edilmesi veri kalite kapısını kaldırmaz.
- LSTM amaç değil, erken sinyalin öngörü değerini sınayan aday araçtır.
- Ürün ve şirket amaç değil, doğrulanmış klinik faydayı sürdürülebilir biçimde ulaştırmanın olası araçlarıdır.
- Basit ve uygulanabilir çözüm, benzer performanstaki karmaşık çözüme tercih edilir.
- Hayvan ve insan arasındaki fark açıkça korunur.
- Her ana bulgu için “bir sonraki doğrulama çalışması” yazılı olarak tanımlanır.
- Yol haritası bulgular geldikçe sürümlenir; vizyon ve bilimsel dürüstlük değişmez.

## Güncel çalışma sırası

- [ ] Aşama 0: veri/protokol ve zaman ayrıştırıcısı doğrulaması
- [ ] Aşama 1: LSTM öncesi kilitli fizyolojik temel ve ilk çıktı olarak kongre bildirisi
- [ ] Aşama 2: tez için zaman serisi tahmin hattı ve LSTM karşılaştırması
- [ ] Aşama 3: translasyon karar kapısı
- [ ] Aşama 4: bağımsız preklinik doğrulama
- [ ] Aşama 5: insan pilot protokolü
- [ ] Aşama 6: klinik doğrulama ve etki programı
- [ ] Aşama 7: ürün doğrulama ve koşullar oluşursa şirketleşme
