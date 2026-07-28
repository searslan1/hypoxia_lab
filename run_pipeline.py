from pathlib import Path

from src.clustering import (
    build_group_phenotype_table,
    find_optimal_k,
    fit_kmeans,
    get_clustering_features,
)
from src.dataset_builder import build_dataset, build_long_dataset
from src.feature_engineering import engineer_features
from src.mixed_models import run_glmm
from src.repeated_measures import run_repeated_measures_lmm
from src.statistics import (
    run_anova,
    run_posthoc,
    run_posthoc_bonferroni,
    run_protocol_validation_anova,
    run_twoway_anova,
)
from src.validation import run_all_validations
from src.visualization import (
    generate_all_visualizations,
    plot_anova_heatmap,
    plot_clustering_results,
    plot_elbow,
    plot_glmm_forest,
    plot_group_phenotype_heatmap,
    plot_strategy_bias_mechanisms,
    plot_twoway_interaction,
)


DATA_DIR = Path("data/processed_files")
OUTPUT_DIR = Path("outputs")

OUTPUT_DIR.mkdir(exist_ok=True)
(OUTPUT_DIR / "figures").mkdir(parents=True, exist_ok=True)


# 1. Build dataset (wide format)
df = build_dataset(DATA_DIR)
df.to_csv(OUTPUT_DIR / "dataset.csv", index=False)
print("Dataset created:", df.shape)


# 2. Build long-format dataset (repeated measures için)
df_long = build_long_dataset(df)
df_long.to_csv(OUTPUT_DIR / "dataset_long.csv", index=False)
print("Long dataset created:", df_long.shape)


# 3. Validation
run_all_validations(df)


# 4. Protokol ispatı — grup-içi One-Way ANOVA (zaman noktaları)
pv_anova = run_protocol_validation_anova(df_long)
pv_anova.to_csv(OUTPUT_DIR / "protocol_validation_anova.csv", index=False)
print("Protocol validation ANOVA:", len(pv_anova), "tests")


# 5. Feature engineering
df_features = engineer_features(df)
df_features.to_csv(OUTPUT_DIR / "features.csv", index=False)
print("Feature dataset created:", df_features.shape)


# 6. Repeated-measures Linear Mixed Models (ana faz analizi)
lmm_results = run_repeated_measures_lmm(df_long)
for (protocol, parameter), table in lmm_results.fixed_effects.items():
    table.to_csv(
        OUTPUT_DIR / f"lmm_fixed_effects_{protocol.lower()}_{parameter}.csv",
        index=False,
    )
lmm_results.model_summary.to_csv(OUTPUT_DIR / "lmm_model_summary.csv", index=False)
lmm_results.phase_contrasts.to_csv(OUTPUT_DIR / "lmm_phase_contrasts.csv", index=False)
lmm_results.interaction_contrasts.to_csv(
    OUTPUT_DIR / "lmm_interaction_contrasts.csv",
    index=False,
)
lmm_results.missing_report.to_csv(OUTPUT_DIR / "lmm_missing_report.csv", index=False)
print("Repeated-measures LMM:", len(lmm_results.model_summary), "models")


# 7. Görselleştirmeler
generate_all_visualizations(df_features, OUTPUT_DIR / "figures", df_long=df_long)


# 8. Gruplar arası One-Way ANOVA (feature bazlı; exploratory)
anova_results = run_anova(df_features)
for feature, table in anova_results.items():
    table.to_csv(OUTPUT_DIR / f"anova_{feature}.csv")


# 9. Two-Way ANOVA (Grup × Zaman interaksiyonu; exploratory)
twoway_results = run_twoway_anova(df_long)
for protocol, table in twoway_results.items():
    table.to_csv(OUTPUT_DIR / f"twoway_anova_{protocol.lower()}.csv", index=False)
print("Two-Way ANOVA:", list(twoway_results.keys()))


# 10. Post-hoc: Tukey HSD
tukey_results = run_posthoc(df_features)
for feature, table in tukey_results.items():
    table.to_csv(OUTPUT_DIR / f"tukey_{feature}.csv", index=False)

# 11. Post-hoc: Bonferroni
bonf_results = run_posthoc_bonferroni(df_features, method="bonferroni")
for feature, table in bonf_results.items():
    table.to_csv(OUTPUT_DIR / f"bonferroni_{feature}.csv", index=False)
print("Bonferroni post-hoc:", len(bonf_results), "features")


# 12. K-Means kümeleme
try:
    X_cluster = get_clustering_features(df_features)
    inertias, optimal_k = find_optimal_k(X_cluster)
    plot_elbow(inertias, OUTPUT_DIR / "figures", suggested_k=optimal_k)
    df_with_phenotype, _, _, feat_cols = fit_kmeans(df_features, n_clusters=optimal_k)
    plot_clustering_results(df_with_phenotype, feat_cols, OUTPUT_DIR / "figures")
    count_table, density_table = build_group_phenotype_table(df_with_phenotype)
    count_table.to_csv(OUTPUT_DIR / "group_phenotype_table.csv")
    density_table.to_csv(OUTPUT_DIR / "group_phenotype_density.csv")
    plot_group_phenotype_heatmap(count_table, OUTPUT_DIR / "figures")
    df_with_phenotype.to_csv(OUTPUT_DIR / "features_with_phenotype.csv", index=False)
    print("Clustering: k=", optimal_k)
except Exception as e:
    print("Clustering skipped:", e)


# 13. Feature-level Linear Mixed Models (supportive/exploratory)
glmm_results = run_glmm(df_features)
for feature, table in glmm_results.items():
    table.to_csv(OUTPUT_DIR / f"lmm_feature_{feature}.csv", index=False)
print("Feature-level LMM:", len(glmm_results), "models")


# 14. Ek görselleştirmeler
FIG_DIR = OUTPUT_DIR / "figures"

# One-Way ANOVA özet ısı haritası
plot_anova_heatmap(str(OUTPUT_DIR / "protocol_validation_anova.csv"), FIG_DIR)

# Two-Way ANOVA interaksiyon grafikleri
plot_twoway_interaction(df_long, FIG_DIR)

# GLMM forest plot (β katsayıları)
plot_glmm_forest(str(OUTPUT_DIR), FIG_DIR)

# Strategy Bias mekanizma ekseni karşılaştırması
plot_strategy_bias_mechanisms(df_features, FIG_DIR)

print("Ek görselleştirmeler oluşturuldu.")

print("Pipeline completed.")
