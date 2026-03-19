import streamlit as st

if "login" not in st.session_state or st.session_state.login==False:
    st.switch_page("app.py")

st.set_page_config(layout="wide")

st.markdown("""
<style>

[data-testid="stSidebarNav"]{display:none;}

.stApp{
background:#f4f6fb;
}

header[data-testid="stHeader"]{
background:#1f7a78;
}

[data-testid="stSidebar"]{
background:linear-gradient(180deg,#4e54c8,#2c2f9e);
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
border-radius:12px;
background:#5a60d1;
color:white;
font-size:20px;
border:none;

display:flex;
align-items:center;
justify-content:center;

padding:0 !important;
margin:0 auto;

white-space:nowrap;
box-sizing:border-box;
}

/* 悬停效果 */

[data-testid="stSidebar"] .stButton button:hover{
background:#4c52c0;
color:white;
}

/* 点击效果 */

[data-testid="stSidebar"] .stButton button:active{
background:#3f45ad;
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

.card{
padding:35px;
border-radius:12px;
color:white;
box-shadow:0 6px 15px rgba(0,0,0,0.08);
display:flex;
justify-content:space-between;
align-items:center;
}

.card1{
background:linear-gradient(135deg,#667eea,#764ba2);
}

.card2{
background:linear-gradient(135deg,#ff7a7a,#ff9966);
}

.card-title{
font-size:26px;
}

.card-number{
font-size:36px;
margin-top:8px;
}

.card-icon{
font-size:60px;
}

.desc{
text-align:center;
font-size:19px;
margin-top:45px;
color:#444;
}

</style>
""",unsafe_allow_html=True)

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

st.markdown('<div class="topbar">黄酮代谢物挖掘平台</div>',unsafe_allow_html=True)

st.markdown('<div class="main-title">Flavonoid Metabolite Mining Platform</div>',unsafe_allow_html=True)
st.markdown('<div class="sub-title">欢迎使用本系统</div>',unsafe_allow_html=True)


col1,col2=st.columns(2)

with col1:

    st.markdown("""
    <div class="card card1">
    <div>
    <div class="card-title">谱图总数量</div>
    <div class="card-number">97,830 张</div>
    </div>
    <div class="card-icon">📊</div>
    </div>
    """,unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="card card2">
    <div>
    <div class="card-title">黄酮谱图数量</div>
    <div class="card-number">48,481 张</div>
    </div>
    <div class="card-icon">🧬</div>
    </div>
    """,unsafe_allow_html=True)

st.markdown("""
<div class="desc">
本平台用于黄酮代谢物谱图数据挖掘与预测分析，挖掘未知黄酮化合物骨架及生物活性，
解析代谢机制，为未知化合物匹配和预测提供可靠的平台。
</div>
""",unsafe_allow_html=True)