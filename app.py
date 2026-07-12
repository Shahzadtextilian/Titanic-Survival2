"""
STEP 2: THE UI (Streamlit)
----------------------------
This is what the user sees in the browser. It:
1. Loads the model you trained (model.pkl)
2. Shows input fields (sliders, dropdowns)
3. Feeds the input into the model
4. Shows the prediction

Run locally with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("titanic_model.pkl")

st.set_page_config(page_title="Titanic Survival Predictor", page_icon="🚢")

st.title("🚢 Titanic Survival Predictor")
st.write("Enter a passenger's details to predict whether they would have survived.")

# --- Input widgets ---
pclass = st.selectbox("Passenger Class", [1, 2, 3], index=2,
                       help="1 = Upper class, 2 = Middle class, 3 = Lower class")
sex = st.radio("Sex", ["Male", "Female"])
age = st.slider("Age", 0, 80, 30)
sibsp = st.number_input("Number of siblings/spouses aboard", 0, 10, 0)
parch = st.number_input("Number of parents/children aboard", 0, 10, 0)
fare = st.slider("Ticket Fare ($)", 0.0, 500.0, 32.0)
embarked = st.selectbox("Port of Embarkation", ["Southampton", "Cherbourg", "Queenstown"])

# --- Convert inputs to the format the model expects ---
sex_val = 0 if sex == "Male" else 1
embarked_val = {"Southampton": 0, "Cherbourg": 1, "Queenstown": 2}[embarked]

input_data = pd.DataFrame([{
    "Pclass": pclass,
    "Sex": sex_val,
    "Age": age,
    "SibSp": sibsp,
    "Parch": parch,
    "Fare": fare,
    "Embarked": embarked_val
}])

# --- Predict ---
if st.button("Predict Survival"):
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    if prediction == 1:
        st.success(f"✅ Likely to SURVIVE — confidence: {probability[1]:.1%}")
    else:
        st.error(f"❌ Likely to NOT survive — confidence: {probability[0]:.1%}")

    st.progress(float(probability[1]))
    st.caption(f"Survival probability: {probability[1]:.1%}")

st.divider()
st.caption("Model: Random Forest Classifier | Trained on the Titanic dataset (891 passengers)")
