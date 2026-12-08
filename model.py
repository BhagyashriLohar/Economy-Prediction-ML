import streamlit as st
import joblib

model = joblib.load("economy.pkl")

st.title("Economy Prediction")

year = st.number_input("Enter the Year:", min_value=2000, max_value=2100, step=1)

if st.button("Predict"):
    prediction = model.predict([[year]])
    st.caption(f"Prediction: {prediction[0]}")