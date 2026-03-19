import streamlit as st

st.set_page_config(
    page_title="黄酮代谢物挖掘平台",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 登录状态
if "login" not in st.session_state:
    st.session_state.login = False

# 登录页隐藏侧边栏
if st.session_state.login == False:
    st.markdown("""
    <style>
    [data-testid="stSidebar"] {display: none;}
    </style>
    """, unsafe_allow_html=True)

# 页面样式
st.markdown("""
<style>

/* 保持你现在的背景 */

.stApp {
    background-color: #fcfcfd;
    background-image: 
        radial-gradient(circle at 15% 20%, rgba(143,167,214,0.15), transparent 40%),
        radial-gradient(circle at 85% 70%, rgba(214,163,199,0.15), transparent 40%),
        radial-gradient(circle at 50% 90%, rgba(143,167,214,0.08), transparent 50%),
        linear-gradient(135deg,#ffffff 0%,#f4f6fb 100%);
}

header[data-testid="stHeader"]{
background:transparent;
}

.title{
text-align:center;
font-size:40px;
font-weight:700;
margin-bottom:60px;
}

/* 控制输入区域宽度 */

.form-box{
width:420px;
margin:auto;
}

/* 输入框 */

.stTextInput input{
border:none;
border-bottom:2px solid #ccc;
border-radius:0;
}

/* 按钮 */

.stButton>button{
width:100%;
height:45px;
border-radius:6px;
background: linear-gradient(90deg,#8fa7d6,#d6a3c7);
color:white;
border:none;
font-size:16px;
}

</style>
""", unsafe_allow_html=True)


def login():

    col1,col2,col3 = st.columns([1,2,1])

    with col2:

        st.markdown('<div class="title">黄酮代谢物挖掘平台</div>', unsafe_allow_html=True)

        st.markdown('<div class="form-box">', unsafe_allow_html=True)

        username = st.text_input("用户名")
        password = st.text_input("密码", type="password")

        if st.button("登录"):

            if username == "flavone" and password == "111":

                st.session_state.login = True
                st.switch_page("pages/首页.py")

            else:

                st.error("用户名或密码错误")

        st.markdown('</div>', unsafe_allow_html=True)


if st.session_state.login:
    st.switch_page("pages/首页.py")
else:
    login()