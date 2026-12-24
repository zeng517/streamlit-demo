import streamlit as st

st.title("我的第一个 Streamlit 应用")
name = st.text_input("请输入你的名字")
if name:
    st.write(f"你好，{name}！")