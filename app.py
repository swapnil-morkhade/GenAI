import streamlit as st
import pandas as pd
import numpy as np

#Title of the app
st.title("Simple Data Analysis App")

#Display a simple text
st.write("This is a simple Streamlit app to demonstrate data analysis capabilities.")


#create a random dataframe
df = pd.DataFrame(
    {
'first_column': np.random.randn(10),
'second_column': np.random.randn(10)

    }
    
)

#Display the dataframe
st.write("Here is a random dataframe:")
st.write(df)

#creayte a line chart

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B','C']
)




st.line_chart(chart_data)
