#####结果展示
#####备份信息
import streamlit as st
import pandas as pd
import plotly.express as px

if "login" not in st.session_state or st.session_state.login == False:
    st.switch_page("app.py")

st.set_page_config(layout="wide")

st.markdown("""
<style>

[data-testid="stSidebarNav"] {display:none;}

.stApp{
background:#f4f6fb;
}

header[data-testid="stHeader"]{
background:#1f7a78;
}

[data-testid="stSidebar"]{
background: linear-gradient(180deg,#4e54c8,#2c2f9e);
}

[data-testid="stSidebar"] *{
color:white;
}

.sidebar-title{
font-size:34px;
font-weight:700;
height:50px;
display:flex;
align-items:center;
justify-content:center;
margin-bottom:10px;
}

[data-testid="stSidebar"] ul{
padding-left:0px;
}

[data-testid="stSidebar"] li{
display:flex;
justify-content:center;
}

[data-testid="stSidebar"] .stPageLink{
font-size:38px;
height:50px;
width:90%;
display:flex;
align-items:center;
justify-content:center;
margin-top:6px;
margin-bottom:6px;
}

/* ===== 统一退出登录按钮 ===== */

[data-testid="stSidebar"] .stButton{
display:flex;
justify-content:center;
margin-top:20px;
margin-bottom:10px;
}

[data-testid="stSidebar"] .stButton button{

width:160px;
height:48px;

display:flex;
align-items:center;
justify-content:center;

padding:0 !important;
margin:0 auto;

border-radius:12px;
background:#5a60d1;
color:white;

font-size:21px;
font-weight:500;

border:none;
box-sizing:border-box;
white-space:nowrap;
}

/* 悬停效果 */

[data-testid="stSidebar"] .stButton button:hover{
background:#4c52c0;
color:white;
}

/* 点击效果 */

[data-testid="stSidebar"] .stButton button:active{
background:#3f45ad;
transform:none;
}

/* 去掉白色焦点框 */

[data-testid="stSidebar"] .stButton button:focus{
outline:none;
box-shadow:none;
}

.topbar{
background:#1f7a78;
padding:18px 25px;
border-radius:8px;
color:white;
font-size:26px;
font-weight:700;
margin-bottom:30px;
}

.main-title{
font-size:30px;
font-weight:700;
margin-bottom:5px;
}

.sub-title{
font-size:17px;
color:#666;
margin-bottom:35px;
}

</style>
""", unsafe_allow_html=True)


st.sidebar.markdown('<div class="sidebar-title">导航</div>', unsafe_allow_html=True)

st.sidebar.page_link("pages/首页.py", label="🏠 首页")
st.sidebar.page_link("pages/数据信息.py", label="📑 数据信息")
st.sidebar.page_link("pages/数据输入.py", label="📂 数据输入")
st.sidebar.page_link("pages/预测分析.py", label="🧠 预测分析")
st.sidebar.page_link("pages/结果展示.py", label="📊 结果展示")
st.sidebar.page_link("pages/备份信息.py", label="💾 备份信息")

if st.sidebar.button("退出登录"):
    st.session_state.login=False
    st.switch_page("app.py")


st.markdown('<div class="topbar">黄酮代谢物挖掘平台</div>', unsafe_allow_html=True)

st.markdown('<div class="main-title">结果展示</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">预测结果可视化</div>', unsafe_allow_html=True)


# =========================
# 读取预测分析结果
# =========================

if "model_df" not in st.session_state:
    st.warning("请先在预测分析页面进行预测")
    st.stop()

df = st.session_state.model_df


col1,col2=st.columns([2,1])

with col1:

    fig=px.bar(
    df,
    x="Model",
    y="Accuracy",
    color="Accuracy",
    color_continuous_scale="viridis",
    title="模型预测准确率"
    )

    fig.update_layout(yaxis_range=[0.6,1])

    st.plotly_chart(fig,use_container_width=True)


with col2:

    st.subheader("模型结果数据")

    st.dataframe(df,use_container_width=True)


st.markdown("---")


st.subheader("是否为黄酮 Flavone")

flavone = st.session_state.flavone

if flavone:
    st.success("预测结果：是黄酮类化合物")
else:
    st.error("预测结果：不是黄酮类化合物")


if flavone and "sidechain" in st.session_state:

    col3,col4=st.columns(2)

    row = st.session_state.sidechain

    with col3:

        st.subheader("侧链化学结构")

        st.success(row[1])

    with col4:

        st.subheader("生物活性")

        st.info(row[2])