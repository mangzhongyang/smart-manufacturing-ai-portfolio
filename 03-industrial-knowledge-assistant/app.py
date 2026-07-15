import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MANUAL = [
    ("启动前检查", "启动前确认急停按钮已释放，检查接线端子、接地和防护罩。确认润滑状态正常后，再进行空载点动测试。"),
    ("温度异常", "电机外壳温度持续升高时，应依次检查通风通道、风扇、环境温度和负载电流。超过额定温升时应停机检查。"),
    ("振动异常", "振动增大可能由地脚松动、联轴器不对中、转子不平衡或轴承磨损造成。先检查紧固件和对中状态。"),
    ("轴承润滑", "按设备点检表规定的周期补充润滑脂。加脂过量同样会造成温升；发现异响、变色或温度升高时应检查轴承。"),
    ("压力波动", "压力频繁波动时，检查传感器零点、管路泄漏、阀门开度和泵入口过滤器是否堵塞。"),
]
titles, docs = zip(*MANUAL)
vectorizer = TfidfVectorizer(analyzer="char", ngram_range=(2, 4))
matrix = vectorizer.fit_transform(docs)

st.set_page_config(page_title="工业知识助手", page_icon="📘")
st.title("📘 工业设备知识助手")
st.caption("离线检索增强问答原型：答案均来自下方所示的手册片段")
question = st.text_input("请输入设备维护问题", "电机温度过高怎么办？")
if question:
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    index = scores.argmax(); score = scores[index]
    st.subheader("建议答案")
    st.write(docs[index])
    st.caption(f"来源：维护手册 / {titles[index]} ｜匹配度：{score:.0%}")
    if score < 0.15:
        st.warning("匹配度较低：请补充设备型号、故障现象和工况；此原型不应替代现场安全规程。")
with st.expander("查看知识库内容"):
    for title, doc in MANUAL:
        st.markdown(f"**{title}**：{doc}")
