#####数据输入
import streamlit as st
import pandas as pd

if "login" not in st.session_state or st.session_state.login==False:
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
padding-top:0px;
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

[data-testid="stSidebar"] .stPageLink{
font-size:38px;
height:50px;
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
margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)


# ===== 左侧导航 =====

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


# ===== 顶部栏 =====

st.markdown('<div class="topbar">黄酮代谢物挖掘平台</div>', unsafe_allow_html=True)

st.markdown('<div class="main-title">数据输入</div>', unsafe_allow_html=True)


# ===== SMILES输入 =====

st.subheader("SMILES输入")

smiles = st.text_input("请输入SMILES")

if st.button("提交SMILES"):
    if smiles:
        st.success("SMILES已提交")
        st.write("输入内容:",smiles)


# ===== MS峰信息输入 =====

st.subheader("MS峰信息输入")

col1,col2,col3 = st.columns(3)

with col1:
    adduct = st.text_input("ADDUCT")

with col2:
    mz = st.text_input("MZ")

with col3:
    intensity = st.text_input("INTENSITY")

if st.button("提交MS数据"):
    if adduct or mz or intensity:
        st.success("MS数据已提交")
        st.write("ADDUCT:",adduct)
        st.write("MZ:",mz)
        st.write("INTENSITY:",intensity)


# ===== 文件上传（只保留这一个） =====

st.subheader("文件上传")

file = st.file_uploader("上传文件")

if file:
    df = pd.read_csv(file)
    st.write(df)


# ===== 开始预测按钮 =====

st.markdown("")

if st.button("开始预测"):
    st.switch_page("pages/预测分析.py")