import cv2
import numpy as np
import streamlit as st
from PIL import Image

st.set_page_config(page_title="视觉质检原型", page_icon="🔍", layout="wide")
st.title("🔍 零件表面视觉质检原型")
st.caption("传统视觉基线：背景差分 + 阈值分割 + 连通域分析")

upload = st.file_uploader("上传零件表面图像", type=["png", "jpg", "jpeg"])
if not upload:
    st.info("上传一张照片开始检测。建议使用光照均匀、背景简单的图像。")
    st.stop()

rgb = np.array(Image.open(upload).convert("RGB"))
gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
blur = cv2.GaussianBlur(gray, (0, 0), 15)
diff = cv2.absdiff(gray, blur)
threshold = st.slider("缺陷敏感度", 5, 80, 25)
mask = cv2.threshold(diff, threshold, 255, cv2.THRESH_BINARY)[1]
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))

count, labels, stats, _ = cv2.connectedComponentsWithStats(mask)
result = rgb.copy(); defects = []
for x, y, w, h, area in stats[1:]:
    if area >= 30:
        defects.append((x, y, w, h, area))
        cv2.rectangle(result, (x, y), (x+w, y+h), (255, 60, 40), 2)

c1, c2, c3 = st.columns(3)
c1.metric("疑似缺陷数", len(defects))
c2.metric("最大候选面积", f"{max([d[4] for d in defects], default=0)} px²")
c3.metric("判定", "需要复核" if defects else "未发现明显缺陷")
left, right = st.columns(2)
left.image(rgb, caption="原始图像", use_container_width=True)
right.image(result, caption="红框：疑似缺陷候选区域", use_container_width=True)
st.warning("该演示使用传统视觉规则，结果需要人工复核；生产部署应使用经真实数据验证的模型。")
