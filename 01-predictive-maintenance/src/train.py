"""Train an unsupervised anomaly detector and save scored data."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["vibration_mm_s", "temperature_c", "pressure_bar", "current_a"]


def main() -> None:
    data = pd.read_csv(ROOT / "data" / "motor_sensor_data.csv", parse_dates=["timestamp"])
    model = IsolationForest(contamination=0.07, random_state=42)
    model.fit(data[FEATURES])
    data["anomaly_score"] = -model.decision_function(data[FEATURES])
    data["is_anomaly"] = model.predict(data[FEATURES]) == -1

    model_dir = ROOT / "models"
    model_dir.mkdir(exist_ok=True)
    joblib.dump({"model": model, "features": FEATURES}, model_dir / "isolation_forest.joblib")
    data.to_csv(ROOT / "data" / "scored_sensor_data.csv", index=False)
    print(f"Training completed: {data['is_anomaly'].sum()} anomalies flagged.")


if __name__ == "__main__":
    main()
