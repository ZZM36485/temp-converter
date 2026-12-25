import streamlit as st

st.set_page_config(page_title="温度转换器", page_icon="🌡️")

st.title("🌡️ 温度转换器")

# 选择转换方向
mode = st.radio("请选择转换方向", ["摄氏度 → 华氏度", "华氏度 → 摄氏度"])

# 输入数值
value = st.number_input("请输入温度", value=0.0, step=0.1)

# 计算并显示结果
if mode == "摄氏度 → 华氏度":
    result = value * 9 / 5 + 32
    st.success(f"{value} ℃ = {result:.2f} ℉")
else:
    result = (value - 32) * 5 / 9
    st.success(f"{value} ℉ = {result:.2f} ℃")
