import streamlit as st
import pandas as pd
import numpy as np

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

@st.cache_data
def fn_load_data():
    iris= load_iris()
    df= pd.DataFrame(iris.data, columns=iris.feature_names)
    df['species']= iris.target
    return df,iris.target_names

df, target_names= fn_load_data()

st.title("Iris Species Classification")

model = RandomForestClassifier()
X= df.drop('species', axis=1)
y= df['species']
model.fit(X,y)

sepal_length =st.sidebar.slider("Sepal Length", float(X['sepal length (cm)'].min()), float(X['sepal length (cm)'].max()), float(X['sepal length (cm)'].mean()))
sepal_width =st.sidebar.slider("Sepal Width", float(X['sepal width (cm)'].min()), float(X['sepal width (cm)'].max()), float(X['sepal width (cm)'].mean()))
petal_length =st.sidebar.slider("Petal Length", float(X['petal length (cm)'].min()), float(X['petal length (cm)'].max()), float(X['petal length (cm)'].mean()))
petal_width =st.sidebar.slider("Petal Width", float(X['petal width (cm)'].min()), float(X['petal width (cm)'].max()), float(X['petal width (cm)'].mean()))

input_data = [[sepal_length, sepal_width, petal_length, petal_width]]

prediction = model.predict(input_data)
predicted_species = target_names[prediction][0]

st.subheader("Predicted Species")
st.write(f"The predicted species is: **{predicted_species}**")

