"""Generate a reproducible synthetic sensor dataset for a motor."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "motor_sensor_data.csv"


def main() -> None:
    rng = np.random.default_rng(42)
    points = 1_200
    timestamps = pd.date_range("2026-01-01", periods=points, freq="min")
    load = 0.55 + 0.2 * np.sin(np.linspace(0, 18, points)) + rng.normal(0, 0.03, points)

    frame = pd.DataFrame({
        "timestamp": timestamps,
        "vibration_mm_s": 2.0 + load * 1.4 + rng.normal(0, 0.18, points),
        "temperature_c": 42 + load * 12 + rng.normal(0, 0.8, points),
        "pressure_bar": 5.6 + load * 0.7 + rng.normal(0, 0.08, points),
        "current_a": 8.5 + load * 4.2 + rng.normal(0, 0.22, points),
        "is_simulated_fault": False,
    })

    # Three short fault episodes: bearing vibration, overheating and current surge.
    for start, column, shift in [(760, "vibration_mm_s", 3.5), (930, "temperature_c", 16), (1080, "current_a", 5.0)]:
        indexes = slice(start, start + 28)
        frame.loc[indexes, column] += shift + rng.normal(0, shift * 0.15, 29)
        frame.loc[indexes, "is_simulated_fault"] = True

    OUTPUT.parent.mkdir(exist_ok=True)
    frame.to_csv(OUTPUT, index=False)
    print(f"Saved {len(frame)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
