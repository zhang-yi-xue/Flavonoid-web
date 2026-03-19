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
border-radius:12px;
background:#5a60d1;
color:white;
font-size:21px;
border:none;

display:flex;
align-items:center;
justify-content:center;

padding:0 !important;
margin:0 auto;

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

# =========================
# 侧边导航
# =========================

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


# =========================
# 页面标题
# =========================

st.markdown('<div class="topbar">黄酮代谢物挖掘平台</div>', unsafe_allow_html=True)

st.markdown('<div class="main-title">备份信息</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">系统全部数据备份展示</div>', unsafe_allow_html=True)


# =========================
# 数据信息列表（复制）
# =========================

st.header("数据信息备份")

data = {
"NUMBER1":[
"5481958-80",
"5280863-254",
"5281654-222",
"344546-1",
"5280863-271",
"138136856-1",
"232990-2",
"3155-13"
],

"SMILES":[
"CC(=CCC1=C2C(=C(C=C1O)O)C(=O)C(=C(O2)C3=C(C=C(C=C3)O)O)CC=C(C)C)C",
"C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O",
"COC1=C(C=CC(=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O",
"COC1=CC2=C(C=C1)C(=O)C(=C(O2)C3=CC=CC=C3)O",
"C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O",
"CCCCCCCCCCCCCC/C=C\\CCCCCCCCCCCCCCCCCC(=O)NC(CO)C(/C=C/CC/C=C/CCCCCC)O",
"CC1C(C(C(C(O1)OC2C(C(C(OC2OC3=CC(=C4C(=O)CC(OC4=C3)C5=CC(=C(C=C5)OC)O)O)CO)O)O)O)O)O",
"CN(C)CCC=C1C2=CC=CC=C2CSC3=CC=CC=C31"
],

"IONMODE":[
"+","+","+","+","+","-","+","+"
],

"ADDUCT":[
"[M+H]+",
"[M+H]+",
"[M+H]+",
"[M+Na]+",
"[M+H]+",
"[M-H]-",
"[M+H]+",
"[M+H]+"
]

}

df = pd.DataFrame(data)

df.insert(0,"ID",range(1,len(df)+1))

st.dataframe(df,use_container_width=True)


# =========================
# 数据输入信息（复制）
# =========================

st.markdown("---")

st.header("数据输入备份")

input_df = pd.DataFrame({
"输入类型":["SMILES","SMILES","SMILES"],
"输入数据":[
"CC(=CCC1=C2C...)",
"C1=CC(=CC=C1...)",
"COC1=C(C=CC...)"
]
})

st.dataframe(input_df,use_container_width=True)


# =========================
# 结果展示信息（同步预测分析）
# =========================

st.markdown("---")

st.header("结果展示备份")

if "model_df" in st.session_state:

    model_df=st.session_state.model_df

    fig=px.bar(
    model_df,
    x="Model",
    y="Accuracy",
    color="Accuracy",
    color_continuous_scale="viridis",
    title="模型预测准确率"
    )

    fig.update_layout(yaxis_range=[0.6,1])

    st.plotly_chart(fig,use_container_width=True)

    st.dataframe(model_df,use_container_width=True)

    st.markdown("---")

    st.subheader("预测结果")

    if st.session_state.flavone:
        st.success("预测结果：是黄酮类化合物")
    else:
        st.error("预测结果：不是黄酮类化合物")

    if "sidechain" in st.session_state:

        row=st.session_state.sidechain

        col1,col2=st.columns(2)

        with col1:
            st.subheader("侧链化学结构")
            st.success(row[1])

        with col2:
            st.subheader("生物活性")
            st.info(row[2])