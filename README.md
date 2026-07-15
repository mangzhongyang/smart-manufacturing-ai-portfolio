# 智能制造 AI 作品集

> 自动化专业本科生｜目标岗位：AI 算法 / AI 应用 / 智能制造实习生

这是一个围绕制造业真实问题构建的端到端作品集。三个项目覆盖设备健康管理、机器视觉质检和工业知识问答，重点展示从数据处理、模型方案到可视化交付的能力。

| 项目 | 制造业问题 | 核心技术 | 展示能力 |
|---|---|---|---|
| [01 预测性维护](01-predictive-maintenance) | 设备突发故障与停机 | Pandas、Isolation Forest、Streamlit | 多传感器异常检测、监控看板 |
| [02 视觉质检](02-visual-inspection) | 人工外观检验效率低 | OpenCV、Streamlit | 图像特征、缺陷定位、交互应用 |
| [03 工业知识助手](03-industrial-knowledge-assistant) | 手册检索与一线排障慢 | TF-IDF、余弦相似度、Streamlit | RAG 基础链路、可追溯回答 |

## 如何演示

每个项目均可独立运行。以项目 1 为例：

```bash
cd 01-predictive-maintenance
pip install -r requirements.txt
python src/generate_data.py
python src/train.py
streamlit run app.py
```

项目 2、3 的启动说明见各自目录中的 README。也可以直接在浏览器打开根目录的 `index.html` 查看作品集主页。

## 适合写进简历的能力

- Python 数据分析与工程化脚本开发
- 无监督异常检测、计算机视觉、文本检索增强问答
- Streamlit 可视化原型与面向业务的结果表达
- 自动化场景理解：传感器、设备状态、质量检测、标准作业流程

## 面试表达（30 秒）

我是一名自动化专业本科生，正在把控制和设备场景知识与 AI 工程能力结合。这个作品集围绕制造业中最典型的三类任务：预测性维护、视觉质检和知识检索。我不仅实现模型，也将结果包装成可操作的监控或问答界面；目前希望在实习中继续学习真实产线数据治理与模型落地。

## 开源使用说明

代码以学习和作品展示为目的。模拟数据仅用于演示，不应直接用于生产决策。
