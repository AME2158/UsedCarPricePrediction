import streamlit as st
import joblib
import pandas as pd

# Page settings
st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚗",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

h1 {
    text-align: center;
    color: #1f4e79;
}

.stButton button {
    width: 100%;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# Header
st.title("🚗 Used Car Price Prediction System")

st.markdown("""
<div style="
background-color:#1f4e79;
padding:20px;
border-radius:15px;
color:white;
text-align:center;
">

<h3>AI Powered Vehicle Price Estimation</h3>

<p>
Predict the estimated market value of a used vehicle using
Machine Learning Regression Model.
</p>

</div>
""", unsafe_allow_html=True)


# Load files
model = joblib.load("model.pkl")
encoders = joblib.load("encoders.pkl")
train = pd.read_csv("train.csv")


# Sidebar
st.sidebar.title("📌 Project Information")

st.sidebar.info("""
**Module:** CIS6005 Computational Intelligence

**Project:** Used Car Price Prediction

**Model Type:** Regression Machine Learning

**Dataset:** Kaggle Used Car Dataset

**Developer:** Mark Esther Angelo
""")


# Input section

st.subheader("🚘 Enter Vehicle Information")

left, right = st.columns(2)


with left:

    brand = st.selectbox(
        "🏷️ Brand",
        sorted(train["brand"].dropna().unique())
    )

    model_name = st.selectbox(
        "🚘 Model Name",
        sorted(train["model"].dropna().unique())
    )

    model_year = st.slider(
        "📅 Model Year",
        1990,
        2026,
        2020
    )

    fuel_type = st.selectbox(
        "⛽ Fuel Type",
        sorted(train["fuel_type"].dropna().unique())
    )

    engine = st.selectbox(
        "⚙️ Engine",
        sorted(train["engine"].dropna().unique())
    )

    transmission = st.selectbox(
        "🔧 Transmission",
        sorted(train["transmission"].dropna().unique())
    )


with right:

    milage = st.slider(
        "🛣️ Mileage",
        0,
        300000,
        50000,
        1000
    )

    ext_col = st.selectbox(
        "🎨 Exterior Colour",
        sorted(train["ext_col"].dropna().unique())
    )

    int_col = st.selectbox(
        "🎨 Interior Colour",
        sorted(train["int_col"].dropna().unique())
    )

    accident = st.selectbox(
        "⚠️ Accident History",
        sorted(train["accident"].dropna().unique())
    )

    clean_title = st.selectbox(
        "✅ Clean Title",
        sorted(train["clean_title"].dropna().unique())
    )


# Prediction button

if st.button("🚀 Predict Car Price"):

    input_data = pd.DataFrame({

        "id": [0],
        "brand": [brand],
        "model": [model_name],
        "model_year": [model_year],
        "milage": [milage],
        "fuel_type": [fuel_type],
        "engine": [engine],
        "transmission": [transmission],
        "ext_col": [ext_col],
        "int_col": [int_col],
        "accident": [accident],
        "clean_title": [clean_title]

    })


    # Convert text values into numbers
    for column in encoders:

        if column in input_data.columns:

            input_data[column] = encoders[column].transform(
                input_data[column].astype(str)
            )


    # Prediction
    prediction = model.predict(input_data)


    st.markdown("### 🎯 Prediction Result")

    st.success(
        f"💰 Estimated Car Price: ${prediction[0]:,.2f}"
    )