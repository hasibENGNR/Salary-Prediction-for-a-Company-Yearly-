import streamlit as st
import joblib
import numpy as np
import pickle

st.title("Salary Prediction App")

st.divider()


st.write("With this app, you can estimations for the salaries of the company employees.")

years = st.number_input("Enter the years at company", min_value=0, step=1)
rate  = st.number_input("Enter the job rate", min_value=0.0, step=0.1)

X = [years, rate]

model=joblib.load("Linearmodel.pkl")

st.divider()

predict=st.button("Press the button for salary prediction")

st.divider()

if predict:

    st.balloons()

    X1=np.array([X])
    X1 = np.array([X])

    prediction = model.predict(X1)

    st.write(f"Salary prediction is {prediction}") 





else:
    "Please press the button for app to make the prediction."




