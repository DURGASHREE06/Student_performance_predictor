import streamlit as st
import pickle
import pandas as pd

model=pickle.load(
open("models/best_model.pkl","rb")
)

st.title("🎓 Student Performance Predictor")

st.write(
"Predict a student's final grade using machine learning."
)

st.markdown("---")
st.subheader("Enter Student Details")

studytime=st.slider(
"Study Time",1,5,3)

failures=st.slider(
"Failures",0,5,0)

absences=st.slider(
"Absences",0,50,5)

G1=st.slider(
"G1 Grade",0,20,10)

G2=st.slider(
"G2 Grade",0,20,10)

if st.button("Predict"):

    input_data=pd.DataFrame({
        "studytime":[studytime],
        "failures":[failures],
        "absences":[absences],
        "G1":[G1],
        "G2":[G2]
    })

    prediction=model.predict(
        input_data
    )

    st.success(
    f"Predicted Final Grade: {prediction[0]:.2f}"
    )