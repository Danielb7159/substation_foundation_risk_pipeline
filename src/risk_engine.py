import numpy as np
import pandas as pd
from pathlib import Path

def run_simulation(n_sims: int = 10000, seed: int = 42) -> pd.DataFrame:
    root = Path(__file__).resolve().parent.parent
    inputs_path = root / "data" / "site_inputs.csv"
    outputs_dir = root / "outputs"
    outputs_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(inputs_path)
    rng = np.random.default_rng(seed)
    rows = []

    for _, row in df.iterrows():
        area = float(row["footing_width_m"]) ** 2
        # Equivalent bearing demand including eccentric overturning moment effect
        moment_term = (6.0 * float(row["moment_knm"])) / (float(row["footing_width_m"]) * area)
        demand_kpa = (float(row["axial_load_kn"]) / area) + 0.25 * moment_term

        capacity_samples = rng.normal(
            loc=float(row["soil_bearing_mean_kpa"]),
            scale=float(row["soil_bearing_std_kpa"]),
            size=n_sims,
        )
        capacity_samples = np.clip(capacity_samples, 10.0, None)

        fos_samples = capacity_samples / demand_kpa
        p_fail = float(np.mean(fos_samples < 1.5))
        mean_fos = float(np.mean(fos_samples))
        p05_fos = float(np.percentile(fos_samples, 5))

        if p_fail < 0.01 and mean_fos >= 2.0:
            status = "PASS"
        elif p_fail < 0.05:
            status = "REVIEW"
        else:
            status = "FAIL"

        rows.append({
            "foundation_id": row["foundation_id"],
            "footing_width_m": float(row["footing_width_m"]),
            "footing_depth_m": float(row["footing_depth_m"]),
            "demand_kpa": round(demand_kpa, 2),
            "mean_fos": round(mean_fos, 3),
            "p05_fos": round(p05_fos, 3),
            "prob_fos_lt_1_5": round(p_fail, 4),
            "status": status,
        })

    summary = pd.DataFrame(rows)
    out_csv = outputs_dir / "risk_summary.csv"
    summary.to_csv(out_csv, index=False)
    print(summary.to_string(index=False))
    print(f"\nSaved: {out_csv}")
    return summary

if __name__ == "__main__":
    run_simulation()
