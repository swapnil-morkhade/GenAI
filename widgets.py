import streamlit as st
import pandas as pd
import numpy as np

st.title("streamlit Text Input")

name= st.text_input("Enter your name:")

age= st.slider("Select your age:", 0, 100, 1)

select_option = st.selectbox("Select an State:", ["Maharashtra", "Gujarat", "Karnataka"])

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B','C']
)

upload_file = st.file_uploader("Upload a file", type=["csv", "xlsx"])



if name and age:
    st.write(f"Hello, {name}!")
    st.write(f"You are {age} years old.")
    st.write(f"You are from {select_option}.")
    st.write(chart_data)
    if upload_file is not None:
        df = pd.read_csv(upload_file)
        st.write(df)

  