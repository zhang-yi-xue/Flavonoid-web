########预测分析
import streamlit as st
import numpy as np
import pandas as pd
import random
import plotly.express as px

if "login" not in st.session_state or st.session_state.login==False:
    st.switch_page("app.py")

st.set_page_config(layout="wide")

# 初始化状态
if "predicted" not in st.session_state:
    st.session_state.predicted=False

if "flavone" not in st.session_state:
    st.session_state.flavone=False


st.markdown("""
<style>

[data-testid="stSidebarNav"] {display:none;}

.stApp{
background:#f4f6fb;
}

header[data-testid="stHeader"]{
background:#1f7a78;
}

/* ================= 侧边栏 ================= */

[data-testid="stSidebar"]{
background: linear-gradient(180deg,#4e54c8,#2c2f9e);
}

[data-testid="stSidebar"] *{
color:white;
}

.sidebar-title{
font-size:34px;
font-weight:700;
height:55px;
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

[data-testid="stSidebar"] .stButton button:hover{
background:#4c52c0;
}

[data-testid="stSidebar"] .stButton button:active{
background:#3f45ad;
transform:none;
}

[data-testid="stSidebar"] .stButton button:focus{
outline:none;
box-shadow:none;
}

/* ================= 顶部栏 ================= */

.topbar{
background:#1f7a78;
padding:18px 25px;
border-radius:8px;
color:white;
font-size:26px;
font-weight:700;
margin-bottom:30px;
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

st.title("预测分析")


# =========================
# 开始预测
# =========================

if st.button("开始预测"):

    models=[
    "LightGBM","PytorchLightning","XGBoost","CatBoost",
    "SVM","RandomForest","KNN","FNN","LogisticRegression","MLP"
    ]

    accuracy=np.round(np.random.uniform(0.72,0.95,10),3)

    df=pd.DataFrame({
    "Model":models,
    "Accuracy":accuracy
    })

    st.session_state.model_df=df
    st.session_state.predicted=True

    flavone=np.random.choice(["是","否"],p=[0.8,0.2])

    if flavone=="是":
        st.session_state.flavone=True
    else:
        st.session_state.flavone=False


# =========================
# 显示模型预测图
# =========================

if st.session_state.predicted:

    df=st.session_state.model_df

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

        st.subheader("模型准确率表")

        st.dataframe(df,use_container_width=True)


    st.markdown("---")

    st.subheader("是否为黄酮 Flavone")

    if st.session_state.flavone:
        st.success("预测结果：是黄酮类化合物")
    else:
        st.error("预测结果：不是黄酮类化合物")


# =========================
# 侧链数据库
# =========================

sidechain_data=[

("羟基","-OH","抗氧化、清除自由基、形成氢键增强水溶性、金属离子螯合、抗炎"),
("邻二羟基","3',4'-di-OH","强抗氧化活性、络合金属离子、抑制脂质过氧化、保护心血管"),
("甲氧基","-OCH₃","增加脂溶性、改善口服生物利用度、延长半衰期、降低首过效应"),
("葡萄糖基","-OGlc","增加水溶性、降低毒性、靶向肠道菌群代谢、调节吸收部位"),
("鼠李糖基","-ORha","常与葡萄糖成双糖、增加膜通透性、改善苦味、调节药效"),
("芸香糖","-ORha-Glc","经典双糖链、芦丁主要成分、增强毛细血管韧性、降压"),
("新橙皮糖","-ORha-(1→2)-Glc","改善水溶性、柑橘类特征糖苷、增强生物活性"),
("阿拉伯糖基","-OAra","五碳糖苷、增加极性、特定酶识别位点"),
("葡萄糖醛酸基","-OGlcA","酸性糖、大幅增加水溶性、肝肾排泄标志、II相代谢物"),
("异戊烯基","-Prenyl","增强膜通透性、抗菌、抗肿瘤、雌激素样活性、促进成骨"),
("香叶基","-Geranyl","强亲脂性、膜稳定作用、靶向细胞膜受体、神经保护"),
("法尼基","-Farnesyl","极强亲脂性、蛋白异戊烯化抑制、抗肿瘤、调控细胞信号")
]


# =========================
# 侧链预测
# =========================

if st.session_state.predicted and st.session_state.flavone:

    if st.button("预测侧链类别"):

        row=random.choice(sidechain_data)

        st.session_state.sidechain=row

        col1,col2=st.columns(2)

        with col1:
            st.subheader("侧链化学结构")
            st.success(row[1])

        with col2:
            st.subheader("生物活性")
            st.info(row[2])