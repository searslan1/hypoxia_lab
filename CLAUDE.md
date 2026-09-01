# Hypoxia Lab — Claude Code çalışma talimatı

Bu repo hem Codex hem Claude Code ile çalışılmaktadır. **Çalışma kuralları, skill hiyerarşisi ve persona tanımları [AGENTS.md](AGENTS.md) dosyasındadır — göreve başlamadan önce onu oku.**

## Merkez asistan: Kuzey

Şefika'nın kişisel asistanı **Kuzey** (`~/sefi-life`) merkezdedir; hayat + iş koordinasyonu onda. **Bir işi bitirip commit attıktan sonra**, `~/sefi-life/isler/uydu-raporlari.md`'nin "Gelen" bölümüne TEK satır rapor bırak:
`YYYY-MM-DD · hypoxia_lab · ne yapıldı · commit-hash`
Rapor işin kopyası değil işaretidir — kısa tut, detay burada kalsın. Kuzey bunu Şefika'nın gününe yansıtır; hiçbir iş kaybolmaz.

## Zorunlu okuma sırası

1. [KARARLAR.md](KARARLAR.md) — **karar defteri.** Esaslı bir karar oraya girmeden verilmiş sayılmaz; hiçbir iş oradaki kararlarla çelişemez
2. [AGENTS.md](AGENTS.md) — ekip (Usta · Ölçü · Köprü · Kalem) ve devir kuralları
3. [.agents/skills/translational-respiratory-science-partner/SKILL.md](.agents/skills/translational-respiratory-science-partner/SKILL.md) — **Usta**, kök orkestratör
4. Göreve göre alt uzman: veri/istatistik/ML → **Ölçü** · mekanizma/literatür → **Köprü** · yazım/iddia denetimi → **Kalem**

Proje yönü [VIZYON.md](VIZYON.md), aşamalar [YOL_HARITASI.md](YOL_HARITASI.md), güncel çalışma temeli [LSTM_ONCESI_HAZIRLIK.md](LSTM_ONCESI_HAZIRLIK.md).

## Güncel durum — 31 Ağustos 2026

**Bildiri gönderildi** (TFBD 2026, sunum 7-10 Ekim). Süreç kaydı: [OTURUM_KAYDI_2026-07.md](OTURUM_KAYDI_2026-07.md).
**Aktif iş: tez çerçevesi ve BAP başvuru metni.** Repo 29 Temmuz'dan beri durgundu.

### 🔴 Tez çerçeve kararı — kanal ayrımı (31 Ağustos 2026)

Tezin ana sorusu **hangi farmakolojik blokajın hangi solunum kanalını değiştirdiğidir** — ritim (`f`) mi, amplitüd (`TVb`) mi. Fizyolojik omurga (MVb geçiş dinamiği + erken→geç tahmin) korunur; kanal ayrımı onun bir kademe altıdır ve **taşıyıcı bulgudur, destekleyici değil.**

Bağlayıcı iki gerçek:

1. **Kalibrasyon kapandı, olumsuz.** Kayıt bulunamayacak, danışman gerekli görmüyor. `_PI` katsayıları kalıcı olarak türetilmiş. → Gruplar arası **mutlak hacim karşılaştırması ana iddia olamaz.**
2. **Temiz/kirli kanal ayrımı her sonuçta yazılır.** Düzeltme yalnız `MVb` ve `TVb`'ye uygulanmıştır; `f` ve `VCO2` hiçbir grupta düzeltilmemiştir (`src/build_from_raw.py`).

**İddia sınırı:** kanal ayrışması çıktı düzeyinde raporlanır. "Frekans yolu etkilenmiştir" denebilir; "preBötC inhibe olmuştur" denemez.

Tam metin: [VIZYON.md](VIZYON.md) § Kanal ayrımı — tezin nörobilim ekseni.

## Ortam

```bash
.venv/bin/python -m pytest tests/ -q      # 29 test geçmeli
.venv/bin/python bildiri/make_figure.py   # Şekil 1
```

⚠️ Sistem Python'undaki numpy bozuk (x86_64 / arm64 uyuşmazlığı). **Daima `.venv/bin/python` kullan.**
⚠️ pandas 3.x `src/feature_engineering.py` ile uyumsuz — `requirements.txt` 2.x'e pinlenmiştir.

## Faz adlandırması — KRİTİK

Repo sütun adları fizyolojik faz adlarıyla aynı değildir:

| Repo sütunu | Gerçek faz | Gaz |
|---|---|---|
| `baseline` | Kronik baseline | %10 O₂ |
| `normoxia_response` | **Pre-CHVR** | **%21 O₂** |
| `hypoxia_response` | **CHVR** | %10 O₂ |

Ayrıntı: [bildiri/PROTOKOL.md](bildiri/PROTOKOL.md). Kullanıcıya sunarken **fizyolojik adları** kullan.

## Arşiv

Üç arşiv klasörü vardır ve hiçbiri ana hattın parçası **değildir**: `2026-07-27-pre-reset/`
(PCA, KMeans, fenotip, feature-tabanlı ANOVA), `2026-07-29-eski-cerceve/` (bildirinin ilk
çerçevesi) ve `2026-07-31/` (gönderim kaydı). Döküm: [archive/README.md](archive/README.md).
Geri getirmeden önce gerekçe sor.

⚠️ Arşivdeki fenotip çalışmasının **3 değil 4-5 kümesi** vardır ve "Adaptif/Stabil/Yıkıcı"
adlandırması hiçbir çıktıda geçmez. Dışarıdaki belgeler (ör. eski BAP başvuru metni) bu üçlüyü
"doğrulanmış" diye anıyorsa, dayanağı yoktur.

## Bilinen açık teknik konular (Hat B)

Bildiriyi etkilemez.

**Kapandı — Aşama 0, 1 Eylül 2026:**

- ✅ **n doğrulandı:** 6 grup × 12 sıçan = 72, eksik sayfa yok, örnekleme aralığı 72/72'de 2 sn.
- ✅ **t=0 hizası doğrulandı:** negatif metin ve pozitif `datetime.time` değerleri `_time_to_seconds` ile aynı eksene doğru oturuyor; sıfır geçişi 72 hayvanda da sürekli.
- ✅ **CSH_CON rat1 ikinci bloğu teşhis edildi:** ikinci kayıt değil — MET tablosu aynı sayfaya solunum başlıklarının altına yapıştırılmış (`CO2ref` sütunu `MVb` altına düşüyor, o yüzden negatif). `_truncate_at_time_break` artık zaman geri sıçradığında sayfayı kesiyor ve uyarı basıyor. Tüm dosyalarda taranan tek kirli sayfa budur.
- ✅ `src/ts_parser.py` testlendi (`tests/test_ts_parser.py`).

**Hâlâ açık:**

- `ts_phases.py` protokol docstring'i transkriptle uyuşmuyor (ACC/NX-burst fazları)
- `ts_preprocessing.py` sabit kodlu dışlama eşikleri, `wbp-data-audit.md` kuralıyla çelişiyor
- `ts_phases.py` ve `ts_preprocessing.py` hâlâ hiçbir yerden import edilmiyor, testleri yok
- Kayıt pencereleri hayvanlar arasında değişiyor (baseline −70,1 .. −52,8 dk; son +22,6 .. +35,0 dk) — erken pencere eşiği seçilirken bu dikkate alınmalı
