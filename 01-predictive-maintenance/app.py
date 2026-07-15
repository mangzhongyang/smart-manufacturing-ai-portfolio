from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "scored_sensor_data.csv"
FEATURES = ["vibration_mm_s", "temperature_c", "pressure_bar", "current_a"]

st.set_page_config(page_title="设备健康监控", page_icon="⚙️", layout="wide")
st.title("⚙️ 电机预测性维护仪表盘")
st.caption("基于 Isolation Forest 的多传感器无监督异常检测演示")

if not DATA_FILE.exists():
    st.error("尚未生成数据。请先依次运行 `python src/generate_data.py` 和 `python src/train.py`。")
    st.stop()

data = pd.read_csv(DATA_FILE, parse_dates=["timestamp"])
window = st.slider("查看最近的数据点", min_value=100, max_value=len(data), value=400, step=50)
view = data.tail(window).copy()
latest = view.iloc[-1]
recent_rate = view["is_anomaly"].mean()
health = max(0, round(100 * (1 - recent_rate * 3)))

col1, col2, col3 = st.columns(3)
col1.metric("设备健康评分", f"{health}/100")
col2.metric("本窗口异常点", int(view["is_anomaly"].sum()))
col3.metric("当前异常分数", f"{latest['anomaly_score']:.3f}")

if bool(latest["is_anomaly"]):
    st.warning("当前状态：检测到异常，建议安排现场巡检。")
else:
    st.success("当前状态：运行稳定，持续监测中。")

st.subheader("传感器趋势与异常点")
metric = st.selectbox("选择传感器", FEATURES, format_func=lambda x: x.replace("_", " "))
fig = px.line(view, x="timestamp", y=metric, title=metric.replace("_", " "))
anomalies = view[view["is_anomaly"]]
fig.add_scatter(x=anomalies["timestamp"], y=anomalies[metric], mode="markers", name="异常", marker={"color": "red", "size": 8})
st.plotly_chart(fig, use_container_width=True)

st.subheader("维护建议")
means = data[FEATURES].mean()
deviation = ((latest[FEATURES] - means) / data[FEATURES].std()).abs().sort_values(ascending=False)
top_sensor = deviation.index[0].replace("_", " ")
st.write(f"当前偏离最明显的指标是 **{top_sensor}**（约 {deviation.iloc[0]:.1f} 个标准差）。")
st.info("建议：核查传感器安装与接线；若数据确认无误，结合设备工况检查轴承润滑、散热与负载波动。")
