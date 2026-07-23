import streamlit as st
import pandas as pd
import joblib

# Set Page Config
st.set_page_config(page_title="Credit Risk Predictor", layout="centered")

# 1. Define list of categorical columns matching your exact lowercase encoder files
categorical_cols = ["sex", "housing", "savings_account", "checking_account"]

# 2. Load model and encoders
@st.cache_resource
def load_artifacts():
    model = joblib.load("extra_tree_credit_model.pkl")
    encoders = {col: joblib.load(f"{col}_encoder.pkl") for col in categorical_cols}
    return model, encoders

try:
    model, encoders = load_artifacts()
except FileNotFoundError as e:
    st.error(f"Missing file: `{e.filename}`. Make sure all .pkl files are in this folder.")
    st.stop()

# 3. Streamlit Form
st.title("Credit Risk Prediction App")
st.write("Enter applicant details to predict credit risk.")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=18, max_value=80, value=35)
    sex = st.selectbox("Sex", ["male", "female"])
    job = st.number_input("Job Level (0 to 3)", min_value=0, max_value=3, value=2)
    housing = st.selectbox("Housing", ["own", "rent", "free"])

with col2:
    saving_accounts = st.selectbox("Saving Accounts", ["little", "moderate", "quite rich", "rich"])
    checking_account = st.selectbox("Checking Account", ["little", "moderate", "rich"])
    credit_amount = st.number_input("Credit Amount", min_value=100, max_value=20000, value=1000, step=100)
    duration = st.number_input("Duration (months)", min_value=1, max_value=72, value=12)

# 4. Prediction Logic
if st.button("Predict Credit Risk", use_container_width=True):
    try:
        # Construct DataFrame
        # Check column names: If your notebook used lowercase, use "age", "sex"...
        # If it used Capitalized, use "Age", "Sex"...
        input_df = pd.DataFrame({
            "Age": [age],
            "Sex": [encoders["sex"].transform([sex])[0]],
            "Job": [job],
            "Housing": [encoders["housing"].transform([housing])[0]],
            "Saving accounts": [encoders["savings_account"].transform([saving_accounts])[0]],
            "Checking account": [encoders["checking_account"].transform([checking_account])[0]],
            "Credit amount": [credit_amount],
            "Duration": [duration]
        })

        # Get Raw Prediction & Probabilities
        prediction = model.predict(input_df)[0]
        
        st.divider()

        # Display result
        # Check string or numeric predictions
        if str(prediction).lower() in ["1", "good"]:
            st.success("### Result: Good Credit Risk\nThe applicant is a low-risk borrower.")
        else:
            st.error("### Result: Bad Credit Risk\nThe applicant is a high-risk borrower.")

        # Inspection panel
        with st.expander("🔍 Debugging & Class Inspection"):
            st.write("**Processed DataFrame sent to model:**")
            st.dataframe(input_df)
            
            st.write(f"**Model Raw Classes:** `{model.classes_}`")
            st.write(f"**Raw Output:** `{prediction}`")

            if hasattr(model, "predict_proba"):
                probs = model.predict_proba(input_df)[0]
                st.write("**Prediction Probabilities:**")
                for cls, prob in zip(model.classes_, probs):
                    st.write(f"- Class `{cls}`: **{prob:.2%}**")

    except Exception as e:
        st.error(f"Error during prediction: {e}")