import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Heart Disease Prediction", layout="wide")

# Load model and data
@st.cache_resource
def load_model():
    with open('model.pkl', 'rb') as file: # tumhara model.pkl ka naam yaha daalna
        model = pickle.load(file)
    return model

@st.cache_data
def load_data():
    df = pd.read_csv('heart.csv') # tumhara dataset ka naam
    return df

model = load_model()
df = load_data()

# Sidebar navigation
st.sidebar.title("Heart Disease App")
page = st.sidebar.radio("Go to", ["Prediction", "Analytics Dashboard"])

# 1. PREDICTION PAGE
if page == "Prediction":
    st.title("❤️ Heart Disease Prediction")
    st.write("Patient ki details bharo aur risk check karo")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 20, 100, 45)
        sex = st.selectbox("Gender", [0, 1], format_func=lambda x: "Female" if x==0 else "Male")
        cp = st.selectbox("Chest Pain Type", [0,1,2,3])
        trestbps = st.number_input("Resting BP", 80, 200, 120)
        chol = st.number_input("Cholesterol", 100, 600, 200)

    with col2:
        fbs = st.selectbox("Fasting Blood Sugar > 120", [0,1])
        restecg = st.selectbox("Rest ECG", [0,1,2])
        thalach = st.number_input("Max Heart Rate", 60, 220, 150)
        exang = st.selectbox("Exercise Induced Angina", [0,1])
        oldpeak = st.number_input("ST Depression", 0.0, 6.0, 1.0)
        slope = st.selectbox("Slope", [0,1,2])
        ca = st.selectbox("Major Vessels", [0,1,2,3])
        thal = st.selectbox("Thal", [0,1,2,3])

    if st.button("Predict", type="primary"):
        input_data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,
                                thalach, exang, oldpeak, slope, ca, thal]])
        prediction = model.predict(input_data)
        prob = model.predict_proba(input_data)[0][1]

        if prediction[0] == 1:
            st.error(f"⚠️ High Risk of Heart Disease - Probability: {prob*100:.2f}%")
        else:
            st.success(f"✅ Low Risk of Heart Disease - Probability: {prob*100:.2f}%")

    st.markdown("---")
    st.button("← Back to Prediction", key="back") # tumhare screenshot wala button

# 2. ANALYTICS DASHBOARD PAGE
elif page == "Analytics Dashboard":
    st.title("📊 Heart Disease Analytics Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Age Distribution")
        fig1, ax1 = plt.subplots()
        sns.histplot(df['age'], bins=20, kde=True, ax=ax1, color='skyblue')
        ax1.set_xlabel("Age")
        st.pyplot(fig1)

    with col2:
        st.subheader("Gender Distribution")
        fig2, ax2 = plt.subplots()
        df['sex'].value_counts().plot(kind='bar', ax=ax2, color=['pink', 'lightblue'])
        ax2.set_xticklabels(['Female', 'Male'])
        st.pyplot(fig2)

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("Cholesterol Distribution")
        fig3, ax3 = plt.subplots()
        sns.boxplot(x=df['chol'], ax=ax3, color='orange')
        st.pyplot(fig3)

    with col4:
        st.subheader("Heart Disease Distribution")
        fig4, ax4 = plt.subplots()
        df['target'].value_counts().plot(kind='pie', autopct='%1.1f%%', ax=ax4,
                                         labels=['No Disease', 'Disease'], colors=['lightgreen', 'red'])
        ax4.set_ylabel("")
        st.pyplot(fig4)

    if st.button("← Back to Prediction"):
        st.session_state.page = "Prediction"
        st.rerun()

# Footer
st.sidebar.markdown("---")
st.sidebar.write("Note: This is for educational purpose only")