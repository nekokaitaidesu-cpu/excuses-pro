import streamlit as st
from excuses import generate_excuse

st.set_page_config(
    page_title="🐸 言い訳ジェネレーター Pro MAX",
    page_icon="🐸",
    layout="centered"
)

st.markdown("""
<style>
body {
    background-color: #f7f7ff;
}
.big {
    font-size: 24px;
}
</style>
""", unsafe_allow_html=True)

st.title("🐸 言い訳ジェネレーター Pro MAX")
st.caption("〜考えなくていい、考えたフリはAIに任せろ〜")

scenario = st.selectbox(
    "📌 状況を選んでください",
    ["遅刻", "返信遅れ", "進捗なし"]
)

style = st.radio(
    "🎭 文体",
    ["誠実風", "ファンタジー風", "哲学者風"],
    horizontal=True
)

if st.button("🙏 言い訳を生成する"):
    excuse = generate_excuse(scenario, style)
    st.markdown("### 📨 生成結果")
    st.success(excuse)
    st.caption("※使用は自己責任でお願いします🐸")
