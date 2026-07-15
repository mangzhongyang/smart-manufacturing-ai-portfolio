# 工业设备预测性维护系统

一个面向智能制造场景的 AI 作品集项目：使用多传感器时序数据识别设备异常，并通过网页仪表盘展示设备健康状态与维护建议。

## 作品集亮点

- **业务问题**：把“定期维修”转为“按设备状态维修”，降低非计划停机风险。
- **AI 方法**：使用 `IsolationForest` 无监督异常检测；不依赖大量已标注的故障样本。
- **工程交付**：包含可复现的模拟数据、训练脚本、模型文件和 Streamlit 可视化应用。
- **自动化结合点**：覆盖振动、温度、压力、电流四类常见工业传感器。

## 快速开始

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/generate_data.py
python src/train.py
streamlit run app.py
```

浏览器打开后可看到设备健康评分、异常传感器、趋势图和维护建议。

## 项目结构

```text
predictive-maintenance-portfolio/
├── app.py                 # 交互式仪表盘
├── requirements.txt
├── src/
│   ├── generate_data.py   # 生成模拟传感器数据
│   └── train.py           # 训练异常检测模型
├── data/                  # 运行后生成
└── models/                # 运行后生成
```

## 简历项目描述（可直接使用）

**工业设备预测性维护系统｜Python、Scikit-learn、Streamlit**  
面向电机设备的振动、温度、压力和电流等多源传感器数据，构建无监督异常检测流程。通过 Isolation Forest 输出设备异常分数，并使用 Streamlit 开发监控仪表盘，展示健康评分、异常定位与维护建议；项目支持从模拟数据生成到模型训练和可视化部署的完整复现。

## 下一步可升级

1. 替换为公开的轴承故障数据集（如 CWRU），并在 README 中加入数据说明。
2. 增加滑动窗口特征、FFT 频域特征，比较 Isolation Forest 与自编码器的效果。
3. 部署到 Streamlit Community Cloud，添加演示链接与界面截图。
