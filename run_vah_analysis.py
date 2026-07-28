"""VAH analizi çalıştırıcı — bildiri hattı.

Üç katman üretir:
  1. VAH kanıtı        : akut kontrol <-> kronik kontrol, eşleşen gaz koşulları
  2. İlaç etkisi       : ilaç grupları <-> CSH_CON, aynı fazda (körelme testi)
  3. Yanıtın yönü      : her grup kendi baseline'ına göre (karma model)

Kullanım:  .venv/bin/python run_vah_analysis.py
"""

from pathlib import Path

import pandas as pd

from src.build_from_raw import build_long_from_raw
from src.vah_analysis import (
    run_drug_vs_control_at_matched_phases,
    run_vah_analysis,
    run_within_group_phase_change,
)

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)


def main() -> None:
    # Danışman görüşmesi (28 Temmuz 2026): data/processed_files ESKİ ve geçersiz
    # bir katsayı setiyle çarpılmıştır. Analiz ham veriden başlar ve yalnızca
    # bugünkü katsayılar uygulanır. Ayrıntı: src/build_from_raw.py
    df_long = build_long_from_raw()
    df_long.to_csv(OUT / "dataset_long_raw.csv", index=False)

    applied = df_long[df_long.calibration_factor != 1.0]
    print(f"Ham veriden üretildi: {df_long['Subject'].nunique()} denek, "
          f"{len(applied)} hücreye kalibrasyon uygulandı")
    print()

    # 1. VAH kanıtı — danışman çerçevesi
    vah = run_vah_analysis(df_long)
    vah.vah_contrasts.to_csv(OUT / "vah_acute_vs_chronic.csv", index=False)
    vah.descriptives.to_csv(OUT / "vah_descriptives.csv", index=False)
    print(f"1. VAH kontrastları     : {len(vah.vah_contrasts)} karşılaştırma")

    # 2. İlaç etkisi — aynı fazda kontrole göre
    drug = run_drug_vs_control_at_matched_phases(df_long)
    drug.to_csv(OUT / "vah_drug_vs_control.csv", index=False)
    print(f"2. İlaç kontrastları    : {len(drug)} karşılaştırma")

    # 3. Yanıtın yönü — grup içi faz değişimi
    within = run_within_group_phase_change(df_long)
    within.to_csv(OUT / "vah_within_group_change.csv", index=False)
    print(f"3. Grup içi değişim     : {len(within)} kontrast")

    print("\nÇıktılar outputs/vah_*.csv altına yazıldı.")


if __name__ == "__main__":
    main()
