import streamlit as st

st.title("My First Streamlit App")
st.write("Hello, welcome to my deployed app!")
name = st.text_input("Enter your name:")
if name:
    st.success(f"Hi {name}, nice to meet you! 👋")
