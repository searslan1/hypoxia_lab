# Hypoxia Lab

> **Kuzey yıldızı:** Elimdeki deneysel verileri fizyolojik olarak en doğru ve en verimli biçimde nasıl değerlendirebilirim; bu verilerden ürettiğim bilgi, gelecekte klinikte insana nasıl dokunabilir?
>
> Projenin bilimsel yönü, insana aktarım basamakları, beklenen somut çıktıları, analitik öncelikleri ve iddia sınırları için [VIZYON.md](VIZYON.md) belgesine bakın. Yeni analiz ve model kararları bu çerçevede alınacaktır. Yayın bir son nokta değil, tanımlanmış bir insan doğrulama adımına giden ara çıktıdır.
>
> Uygulama sırası ve karar kapıları: [YOL_HARITASI.md](YOL_HARITASI.md) — **kongre için LSTM öncesi fizyolojik analiz → tez için LSTM ve basit modellerle karşılaştırma → preklinik ve insan doğrulaması → klinik etki → koşullar oluşursa ürünleşme ve şirketleşme.**
>
> 🔴 **Tezin ana sorusu (31 Ağustos 2026):** farmakolojik blokaj ventilasyonu **hangi kanaldan** değiştiriyor — ritim (`f`) mi, amplitüd (`TVb`) mi? Kanal ayrımı taşıyıcı bulgudur. `f` ve `VCO2` kalibrasyon düzeltmesi görmemiş temiz kanallardır; `MVb` ve `TVb` düzeltilmiştir ve kalibrasyon kaydı bulunamayacaktır. Ayrıntı: [VIZYON.md](VIZYON.md) § Kanal ayrımı.
>
> Şu anki çalışma alanı ve tamamlanma ölçütleri: [LSTM_ONCESI_HAZIRLIK.md](LSTM_ONCESI_HAZIRLIK.md). Bu aşama yalnızca kongreye değil, güvenilir LSTM veri setine ve hedef tanımına hazırlanır.
>
> Projeye özel çalışma personası: [Baş Translasyonel Bilim Ortağı](.agents/skills/translational-respiratory-science-partner/SKILL.md). Repo içindeki esaslı kararlar bu tek kök bilimsel direktör tarafından yönetilir.
>
> Veri ve modelleme uzmanı: [Hipoksi Veri ve Modelleme Uzmanı](.agents/skills/hypoxia-data-methodologist/SKILL.md). Ham WBP, QC, karma modeller, zaman serisi ve LSTM analizleri ana personanın bilimsel yönü altında bu uzmanlık sistemiyle yürütülür.
>
> Skill hiyerarşisi: [Persona ve skill hiyerarşisi](.agents/skills/translational-respiratory-science-partner/references/team-architecture.md). Tek kök orkestratör görevleri alt uzmanlara sınırlandırılmış briflerle verir ve kullanıcıya tek bütünleşik sonuç sunar.

Bu proje, hipoksi deneylerinden elde edilen fizyolojik verileri işleyip analiz etmek için bir Python pipeline'ı sunar. Ham Excel dosyalarından başlayarak, veri temizleme, öznitelik mühendisliği ve istatistiksel analiz adımlarını otomatikleştirir.

### Proje Amacı
Hipoksiye maruz bırakılan deneklerden (ör. ratlar) elde edilen solunum ve metabolik verilerin işlenmesi, gruplar arası karşılaştırmaların yapılması ve fizyolojik anlamlı özniteliklerin çıkarılması.

### Klasör ve Dosya Yapısı

```
hypoxia_lab/
├── run_pipeline.py      # Ana script
├── src/
│   ├── parser.py        # Excel okuma ve blok çıkarma
│   ├── dataset_builder.py
│   ├── feature_engineering.py
│   ├── validation.py
│   ├── statistics.py    # ANOVA ve Tukey HSD
│   ├── clustering.py    # K-Means kümeleme, Elbow
│   ├── repeated_measures.py # Repeated-measures LMM ana faz analizi
│   ├── mixed_models.py  # Feature-level LMM (destekleyici)
├── data/
│   ├── raw-data/        # Ham Excel dosyaları
│   └── processed_files/ # Pipeline'ın okuduğu dosyalar (*.xlsx)
├── outputs/             # dataset.csv, features.csv, lmm_*.csv, anova_*.csv,
                        # tukey_*.csv, group_phenotype_table.csv, figures/
├── notebooks/
│   └── exploration.ipynb
└── requirements.txt
```

### Excel Veri Formatı

Pipeline, `data/processed_files/` altındaki Excel (.xlsx) dosyalarını bekler.

**Dosya adı formatı:** `{num}_{num}_{GRUP_ADI}_fR_Vt.xlsx` veya `{num}_{num}_{GRUP_ADI}_V_VCO2.xlsx`

Örnek: `processed_1_1_CON_fR_Vt.xlsx`, `processed_3_1_CSH_CON_V_VCO2.xlsx`

**Excel yapısı:** Her sayfada bloklar (f, TVb, MVb, VCO2) şu sırayla bulunur:
- Blok adı satırı (f, TVb, MVb veya VCO2)
- Header satırı: baseline, hvr (veya hvr trial 1/2), post_hvr
- 12 satır veri (her biri bir denek)

**fR_Vt dosyaları:** f (solunum frekansı) ve TVb (tidal hacim) blokları.
**V_VCO2 dosyaları:** MVb (dakikalık ventilasyon) ve VCO2 (metabolik) blokları.

Çoklu HVR sütunları (örn. 2 deneme) otomatik olarak ortalamaya alınır.

### Kurulum

1. Python 3.8+ kurulu olmalıdır.
2. Bağımlılıkları yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

### Kullanım

1. Excel dosyalarını `data/processed_files/` klasörüne yerleştirin.
2. Pipeline'ı çalıştırın:
   ```bash
   python run_pipeline.py
   ```
3. Sonuçlar `outputs/` klasöründe:
   - `dataset.csv` – ham + birleştirilmiş veri
   - `features.csv` – öznitelik mühendisliği çıktısı
   - `lmm_model_summary.csv` – repeated-measures LMM model özetleri
   - `lmm_fixed_effects_{protocol}_{parameter}.csv` – ana faz analizinin sabit etki katsayıları
   - `lmm_phase_contrasts.csv` – grup içi faz-baseline kontrastları
   - `lmm_interaction_contrasts.csv` – ilaç gruplarının referans kontrol grubuna göre faz değişimi farkları
   - `lmm_missing_report.csv` – Grup x Parametre x Faz gözlem sayısı ve eksik veri raporu
   - `anova_{feature}.csv` – ANOVA tabloları
   - `tukey_{feature}.csv` – post-hoc Tukey HSD karşılaştırmaları
   - `group_phenotype_table.csv` – Grup x Fenotip yoğunluk tablosu
   - `lmm_feature_{feature}.csv` – feature-level LMM destekleyici sonuçları
   - `figures/` – boxplot, korelasyon, PCA, elbow, clustering, heatmap

### Pipeline Akışı

1. **Veri Parsingi:** Excel dosyalarından f, TVb, MVb, VCO2 blokları çıkarılır.
2. **Veri Seti Oluşturma:** fR_Vt ve V_VCO2 dosyaları Subject+Group üzerinden birleştirilir.
3. **Doğrulama:** Sütunlar, grup büyüklükleri, sayısal aralıklar kontrol edilir.
4. **Öznitelik Mühendisliği:** MVb_Response, Central_Plasticity, Strategy_Bias vb. hesaplanır.
5. **Ana İstatistik:** Repeated-measures LMM (`Value ~ Group * Phase + (1|Subject)`).
6. **Destekleyici İstatistik:** ANOVA, Tukey HSD, feature-level LMM analizleri.
7. **Kümeleme:** K-Means ile fenotip belirleme, Elbow metodu, Grup x Fenotip tablosu.

### Gereksinimler

- pandas>=2.0, numpy>=1.24, openpyxl>=3.1
- statsmodels>=0.14, scikit-learn>=1.3
- seaborn>=0.13, matplotlib>=3.8

### Testler

```bash
pytest tests/ -v
```

### Notlar

- Kodlar modülerdir; her adım ayrı import edilip kullanılabilir.
- Feature-level özniteliklerde eksik değerler grup medyanı ile doldurulur; repeated-measures LMM ham faz değerlerinde imputation yapmaz.
- `hypoxia_lab.ipynb` Google Colab için yazılmıştır; farklı Excel formatı kullanır (`data_files/`, hx_burst/baseline/hhvr). Lokal pipeline ile uyumlu değildir.

---
Her türlü katkı ve geri bildirim için iletişime geçebilirsiniz.
