import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("sleep_efficiency_model.pkl")

st.title("Sleep Efficiency Prediction App 💤")
st.write("Enter your daily metrics below to estimate your sleep efficiency.")

# Input fields
sleep_duration = st.number_input("Sleep Duration (hours)", 0.0, 15.0, 7.0)
rem_sleep = st.number_input("REM Sleep %", 0.0, 100.0, 20.0)
deep_sleep = st.number_input("Deep Sleep %", 0.0, 100.0, 25.0)
light_sleep = st.number_input("Light Sleep %", 0.0, 100.0, 55.0)
awakenings = st.number_input("Number of Awakenings", 0, 15, 2)
caffeine = st.number_input("Caffeine Intake (mg)", 0, 500, 50)
alcohol = st.number_input("Alcohol Intake (units)", 0, 10, 0)
exercise = st.number_input("Exercise Frequency (hours/week)", 0, 20, 3)
stress = st.slider("Stress Level (1 = low, 10 = high)", 1, 10, 5)

# Predict button
if st.button("Predict Sleep Efficiency"):
    features = np.array([[sleep_duration, rem_sleep, deep_sleep, light_sleep,
                          awakenings, caffeine, alcohol, exercise, stress]])
    prediction = model.predict(features)[0]
    st.success(f"✅ Estimated Sleep Efficiency: **{prediction:.2f}%**")
