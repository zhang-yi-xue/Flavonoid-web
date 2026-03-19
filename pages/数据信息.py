#####数据信息
import streamlit as st
import pandas as pd

if "login" not in st.session_state or st.session_state.login == False:
    st.switch_page("app.py")

st.set_page_config(layout="wide")

st.markdown("""
<style>

[data-testid="stSidebarNav"]{display:none;}

.stApp{
background:#eef1f5;
}

header[data-testid="stHeader"]{
background:#1f7a78;
}

/* ================= 侧边栏统一 ================= */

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

/* 导航按钮统一 */

[data-testid="stSidebar"] .stPageLink{
font-size:38px;
height:50px;
width:90%;
display:flex;
align-items:center;
justify-content:center;
margin-top:6px;
margin-bottom:6px;
border-radius:8px;
}

/* hover */

[data-testid="stSidebar"] .stPageLink:hover{
background:rgba(255,255,255,0.15);
}


/* ================= 退出登录按钮统一 ================= */

[data-testid="stSidebar"] .stButton{
display:flex;
justify-content:center;
margin-top:20px;
margin-bottom:10px;
}

[data-testid="stSidebar"] .stButton button{
width:160px;
height:50px;
border-radius:10px;
background:#5a60d1;
color:white;
font-size:26px;
border:none;
transition:0.15s;

display:flex;
align-items:center;
justify-content:center;

padding:0 !important;
margin:0 auto;

box-sizing:border-box;
white-space:nowrap;
}

/* hover */

[data-testid="stSidebar"] .stButton button:hover{
background:#4c52c0;
}

/* 点击不位移 */

[data-testid="stSidebar"] .stButton button:active{
background:#3f45ad;
transform:none;
}

/* 去掉白框 */

[data-testid="stSidebar"] .stButton button:focus{
outline:none;
box-shadow:none;
}


/* ================= 顶部条 ================= */

.topbar{
background:#1f7a78;
padding:18px 25px;
border-radius:8px;
color:white;
font-size:26px;
font-weight:700;
margin-bottom:30px;
}

/* ================= 标题 ================= */

.main-title{
font-size:30px;
font-weight:700;
margin-bottom:5px;
}

.sub-title{
font-size:18px;
color:#666;
margin-bottom:25px;
}

/* ================= 搜索卡片 ================= */

.search-card{
background:white;
padding:20px 25px;
border-radius:10px;
margin-bottom:25px;
box-shadow:0 2px 6px rgba(0,0,0,0.05);
}

/* ================= 输入框 ================= */

.stTextInput input{
background:white !important;
border:2px solid #cfd6e4 !important;
border-radius:8px !important;
height:40px;
padding:6px 10px;
font-size:15px;
}

.stTextInput input:focus{
border:2px solid #4e54c8 !important;
box-shadow:0 0 4px rgba(78,84,200,0.3);
}

/* ================= 表格 ================= */

.table-card{
background:white;
padding:20px;
border-radius:12px;
box-shadow:0 2px 6px rgba(0,0,0,0.05);
}

[data-testid="stDataFrame"] th{
color:#3f51b5 !important;
font-size:16px !important;
font-weight:700 !important;
}

[data-testid="stDataFrame"] td{
font-size:15px !important;
}

[data-testid="stDataFrame"] tbody tr{
height:45px;
}

</style>
""", unsafe_allow_html=True)


# ======================
# 侧边导航
# ======================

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


# ======================
# 页面标题
# ======================

st.markdown('<div class="topbar">黄酮代谢物挖掘平台</div>', unsafe_allow_html=True)

st.markdown('<div class="main-title">数据信息</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">化合物质谱数据库信息</div>', unsafe_allow_html=True)


# ======================
# 数据
# ======================

data={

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

"IONMODE":["+","+","+","+","+","-","+","+"],

"ADDUCT":[
"[M+H]+","[M+H]+","[M+H]+","[M+Na]+",
"[M+H]+","[M-H]-","[M+H]+","[M+H]+"
],

"MZ":[
"[241.049222,311.05456,242.053018,165.018164,...]",
"[287.0545,287.14612,202.05777,108.06844,...]",
"[317.065,317.202,325.192,317.029,...]",
"[134.97886,61.011429,170.963415,152.952615,...]",
"[167.0118,287.0555,105.0564,147.0268,...]",
"[742.7083,530.5301,712.6977,504.515,...]",
"[303.08826,449.14676,153.01614,611.19904,...]",
"[203.0858,223.0579,117.0702,218.1093,...]"
],

"INTENSITY":[
"[100.0,16.39421,16.130476,...]",
"[100.0,20.835033,16.41175,...]",
"[100.0,10.3,3.1,...]",
"[100.0,78.428082,76.200419,...]",
"[100.0,81.441618,48.7606,...]",
"[100.0,50.05005,30.03003,...]",
"[100.0,43.082637,23.58403,...]",
"[100.0,98.5489,76.5906,...]"
]

}

df=pd.DataFrame(data)
df.insert(0,"ID",range(1,len(df)+1))


# ======================
# 搜索区域
# ======================

st.markdown('<div class="search-card">',unsafe_allow_html=True)

col1,col2,col3,col4=st.columns([3,3,1,1])

with col1:
    number_search=st.text_input("编号搜索")

with col2:
    smiles_search=st.text_input("SMILES搜索")

with col3:
    search_button=st.button("搜索")

with col4:
    st.button("新增")

st.markdown('</div>',unsafe_allow_html=True)


# ======================
# 搜索逻辑
# ======================

result=df

if search_button:

    if number_search:
        result=result[result["NUMBER1"].str.contains(number_search)]

    if smiles_search:
        result=result[result["SMILES"].str.contains(smiles_search)]


# ======================
# 表格
# ======================

st.markdown('<div class="table-card">',unsafe_allow_html=True)

st.dataframe(
result,
use_container_width=True,
hide_index=True
)

st.markdown('</div>',unsafe_allow_html=True)