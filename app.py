import streamlit as st
import numpy as np
import joblib

model = joblib.load("Delhi_Weather_Model.pkl")

st.title("Delhi Weather Forecasting")
st.write("Predict tomorrow's average temperature using Machine Learning.")

st.header("Enter Weather Information")

lag_1 = st.number_input("Today's Average Temperature (°C)", value=30.0)
lag_7 = st.number_input("Temperature 7 Days Ago (°C)", value=29.0)
rolling_mean_7 = st.number_input("7-Day Average Temperature (°C)", value=30.0)

if st.button("Predict Temperature"):
    input_data = np.array([[lag_1, lag_7, rolling_mean_7]])
    prediction = model.predict(input_data)

    st.success(
        f"Predicted Next-Day Temperature: {prediction[0]:.2f} °C"
    )
    st.info("City: Delhi")
