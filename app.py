
import streamlit as st
import joblib
import numpy as np

model = joblib.load('model.pkl')

st.title("Student Math Score Predictor")

gender = st.selectbox("Gender", [0, 1])
ethnicity = st.selectbox("Race/Ethnicity", [0, 1, 2, 3, 4])
parent_edu = st.selectbox("Parental Education Level", [0, 1, 2, 3, 4, 5])
lunch = st.selectbox("Lunch Type", [0, 1])
test_prep = st.selectbox("Test Preparation", [0, 1])
reading = st.slider("Reading Score", 0, 100, 70)
writing = st.slider("Writing Score", 0, 100, 70)

features = np.array([[gender, ethnicity, parent_edu, lunch, test_prep, reading, writing]])

if st.button("Predict Math Score"):
    prediction = model.predict(features)[0]
    st.success(f"Predicted Math Score: {round(prediction, 2)}")
