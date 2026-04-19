import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt

st.title("AI Dashboard")

file = st.file_uploader("Upload CSV")

if file:
    df = pd.read_csv(file)
    st.write(df.head())

    col1 = st.selectbox("Feature1", df.columns)
    col2 = st.selectbox("Feature2", df.columns)

    if st.button("Predict"):
        preds = []
        for _, row in df.iterrows():
            res = requests.post(
                "http://127.0.0.1:8000/v1/predict",
                json={
                    "feature1": float(row[col1]),
                    "feature2": float(row[col2])
                },
                headers={"authorization": "dummy"}
            )
            preds.append(res.json()["prediction"][0])

        df["prediction"] = preds

        st.write(df)

        fig, ax = plt.subplots()
        ax.plot(df["prediction"])
        st.pyplot(fig)