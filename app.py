import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Credit Scoring System",
    page_icon="💳",
    layout="wide"
)

# Load trained model and files
model = joblib.load("credit_scoring_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")
feature_info = joblib.load("feature_info.pkl")

# Website heading
st.title("💳 AI Credit Scoring System")
st.write("Machine Learning Based Credit Risk Prediction")
st.markdown("---")

st.subheader("Enter Customer Financial Details")

user_input = {}

# Input form
with st.form("credit_form"):

    st.subheader("Numerical Details")

    for col in feature_info["numeric"]:
        user_input[col] = st.number_input(
            col.replace("_", " ").title(),
            min_value=float(feature_info["minimum"][col]),
            max_value=float(feature_info["maximum"][col]),
            value=float(feature_info["medians"][col])
        )

    st.subheader("Categorical Details")

    for col in feature_info["categorical"]:
        user_input[col] = st.selectbox(
            col.replace("_", " ").title(),
            feature_info["categories"][col]
        )

    submit = st.form_submit_button("Predict Credit Risk")

# Prediction
if submit:

    input_df = pd.DataFrame([user_input])

    # Convert categorical data into numerical columns
    input_encoded = pd.get_dummies(
        input_df,
        drop_first=True,
        dtype=int
    )

    # Match training feature columns
    input_encoded = input_encoded.reindex(
        columns=feature_columns,
        fill_value=0
    )

    prediction = model.predict(input_encoded)[0]
    probabilities = model.predict_proba(input_encoded)[0]

    st.markdown("---")
    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("✅ Predicted Credit Category: GOOD")
        predicted_probability = probabilities[1]
    else:
        st.error("⚠️ Predicted Credit Category: BAD")
        predicted_probability = probabilities[0]

    st.metric(
        "Model-estimated probability",
        f"{predicted_probability * 100:.2f}%"
    )

    st.info(
        "This is an educational machine learning prediction, "
        "not an actual loan approval or rejection."
    )
