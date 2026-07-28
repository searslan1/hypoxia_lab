# Hypoxia Lab — Claude Code çalışma talimatı

Bu repo hem Codex hem Claude Code ile çalışılmaktadır. **Çalışma kuralları, skill hiyerarşisi ve persona tanımları [AGENTS.md](AGENTS.md) dosyasındadır — göreve başlamadan önce onu oku.**

## Zorunlu okuma sırası

1. [AGENTS.md](AGENTS.md) — skill hiyerarşisi ve devir kuralları
2. [.agents/skills/translational-respiratory-science-partner/SKILL.md](.agents/skills/translational-respiratory-science-partner/SKILL.md) — kök orkestratör
3. Veri/istatistik/ML görevi varsa: [.agents/skills/hypoxia-data-methodologist/SKILL.md](.agents/skills/hypoxia-data-methodologist/SKILL.md)

Proje yönü [VIZYON.md](VIZYON.md), aşamalar [YOL_HARITASI.md](YOL_HARITASI.md), güncel çalışma temeli [LSTM_ONCESI_HAZIRLIK.md](LSTM_ONCESI_HAZIRLIK.md).

## Güncel durum — 27 Temmuz 2026

**Aktif iş: kongre bildirisi.** Son tarih 31 Temmuz 2026. Çalışma dosyaları [bildiri/](bildiri/) altındadır.

İki analiz hattı ayrılmıştır ve karıştırılmamalıdır:

| | Hat A — Bildiri | Hat B — Tez/LSTM |
|---|---|---|
| Veri | `data/processed_files/` (faz özetleri) | `data/raw-data2/` (ham zaman serisi) |
| Yöntem | Tekrarlı ölçüm karma modeli | Zaman serisi + basit modeller + LSTM |
| n | akut 24, kronik 70 | ~72 sıçan, doğrulanacak |
| Durum | ✅ analiz hazır, danışman onayı bekliyor | ⏸ Aşama 0 açık, Ağustos'ta başlar |

**Hat A, Hat B'yi beklemez.** Ham zaman ekseni sorunları bildiriyi geçersiz kılmaz.

## Ortam

```bash
.venv/bin/python -m pytest tests/ -q      # 17 test geçmeli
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

PCA, KMeans, fenotip sınıflandırması, feature-tabanlı ANOVA/Tukey ve eski kongre belgeleri
`archive/2026-07-27-pre-reset/` altına taşınmıştır. Bunlar ana hattın parçası **değildir**;
VIZYON.md gereği tezin taşıyıcı kolonları olmayacaktır. Geri getirmeden önce gerekçe sor.

## Bilinen açık teknik konular (Hat B)

Bunlar Ağustos'ta çözülecek, bildiriyi etkilemez:

- `src/ts_*` modülleri hiçbir yerden import edilmiyor, testleri yok
- `ts_phases.py` protokol docstring'i transkriptle uyuşmuyor (ACC/NX-burst fazları)
- CSH_CON rat1 ham sayfasında sonda fizyolojik olmayan ikinci bir blok var (MVb negatif)
- Ham veride negatif zamanlar metin, pozitif zamanlar `datetime.time` — t=0 hizası doğrulanmadı
- `ts_preprocessing.py` sabit kodlu dışlama eşikleri, `wbp-data-audit.md` kuralıyla çelişiyor
