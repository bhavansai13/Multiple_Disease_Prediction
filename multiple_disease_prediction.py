# -*- coding: utf-8 -*-
"""
Created on Mon Jan 13 21:44:37 2025

@author: saibh
"""
import streamlit as st
import pickle
from streamlit_option_menu import option_menu

st.set_page_config(page_title="Multiple Disease Prediction", layout="wide", page_icon="👨‍🦰🤶")

# Load the model
diabetes_model = pickle.load(open('C:/Users/saibh/OneDrive/Desktop/Multiple_disease_prediction/saved_models/diabetes_model (2).sav', 'rb'))
heart_disease_model = pickle.load(open('C:/Users/saibh/OneDrive/Desktop/Multiple_disease_prediction/saved_models/heart_disease_model_1.sav','rb'))
liver_disease_model = pickle.load(open('C:/Users/saibh/OneDrive/Desktop/Multiple_disease_prediction/saved_models/liver_disease.sav','rb'))

# Sidebar navigation
with st.sidebar:
    selected = option_menu("Multiple Disease Prediction",
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Liver Disease Prediction'],
                           menu_icon='hospital-fill',
                           icons=['activity', 'heart', 'person'],
                           default_index=0)

if selected == 'Diabetes Prediction':
    st.title("Diabetes Prediction Using Machine Learning")

    # Input fields with automatic session state updates
    glucose = st.number_input("Enter Glucose level:", min_value=0.0, step=0.1)
    blood_pressure = st.number_input("Enter Blood Pressure:", min_value=0.0, step=0.1)
    skin_thickness = st.number_input("Enter Skin Thickness:", min_value=0.0, step=0.1)
    insulin = st.number_input("Enter Insulin level:", min_value=0.0, step=0.1)
    bmi = st.number_input("Enter Body Mass Index (BMI):", min_value=0.0, step=0.1)
    age = st.number_input("Enter Age:", min_value=0, step=1)

    # Default result message
    diabetes_result = ""

    if st.button("Diabetes Test Result"):
        # Validate inputs
        if glucose == 0.0 or blood_pressure == 0.0 or skin_thickness == 0.0 or insulin == 0.0 or bmi == 0.0 or age == 0:
            st.error("Please enter valid inputs in all fields!")
        else:
            # Prepare input for prediction
            user_input = [[glucose, blood_pressure, skin_thickness, insulin, bmi, age]]
            
            # Make prediction
            prediction = diabetes_model.predict(user_input)
            st.write("Prediction Probabilities:", diabetes_model.predict_proba(user_input))  # Debugging

            # Interpret result
            if prediction[0] == 1:
                diabetes_result = "The person has diabetes"
            else:
                diabetes_result = "The person does not have diabetes"
    
    st.success(diabetes_result)

# Load the heart disease model
  # Update with your model path

if selected == 'Heart Disease Prediction': 
    st.title("Heart Disease Prediction Using Machine Learning")
    # Input fields
    age = st.number_input("Enter age (e.g., 45):", min_value=0, step=1)
    Gender = st.number_input("Enter gender (1 = Male, 0 = Female):")
    cp = st.number_input("Enter chest pain type (0-3):")
    trestbps = st.number_input("Enter Resting Blood Pressure (mm Hg):", min_value=0.0, step=0.1)
    chol = st.number_input("Enter Cholesterol Level (mg/dl):", min_value=0.0, step=0.1)
    fbs = st.number_input("Enter fasting blood sugar > 120 mg/dl (1 = True, 0 = False):")
    restecg = st.number_input("Enter resting electrocardiographic results (0-2):")
    thalach = st.number_input("Enter Maximum Heart Rate Achieved:", min_value=0, step=1)
    exang = st.number_input("Enter exercise-induced angina (1 = Yes, 0 = No):")
    oldpeak = st.number_input("Enter ST Depression Induced by Exercise Relative to Rest:", min_value=0.0, step=0.1)
    slope = st.number_input("Enter slope of the peak exercise ST segment (0-2):")
    ca = st.number_input("Enter number of major vessels (0-4):")
    thal = st.number_input("Enter thalassemia (0 = None, 1 = Fixed defect, 2 = Normal, 3 = Reversible defect):")

    # Default result message
    heart_disease_result = ""

    if st.button("Heart Disease Test Result"):
        # Validate inputs
        if age == 0 or trestbps == 0.0 or chol == 0.0 or thalach == 0 or oldpeak == 0.0 or ca == 0:
            st.error("Please enter valid inputs in all fields!")
        else:
            # Prepare input for prediction
            user_input = [[age, Gender, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]]
            # Convert categorical inputs to numerical
            user_input[0][1] = 1 if user_input[0][1] == 'Male' else 0  # Example conversion, adjust as per your model preprocessing

            # Make prediction
            prediction = heart_disease_model.predict(user_input)
            st.write("Prediction Probabilities:", heart_disease_model.predict_proba(user_input))  # Debugging

            # Interpret result
            if prediction[0] == 1:
                heart_disease_result = "The person has heart disease"
            else:
                heart_disease_result = "The person does not have heart disease"
    
    st.success(heart_disease_result)
    
if selected=='Liver Disease Prediction': 
    st.title("Liver Disease Prediction Using Machine Learning")
        
    age = st.number_input("Enter Age (e.g., 45):", min_value=0, step=1)
    total_bilirubin = st.number_input("Enter Total Bilirubin (mg/dL):", min_value=0.0, step=0.1)
    direct_bilirubin = st.number_input("Enter Direct Bilirubin (mg/dL):", min_value=0.0, step=0.1)
    alkaline_phosphotase = st.number_input("Enter Alkaline Phosphotase (U/L):", min_value=0, step=1)
    Total_Protiens = st.number_input("Enter Total Proteins (g/dL):", min_value=0.0, step=0.1)
    albumin_globulin_ratio = st.number_input("Enter Albumin and Globulin Ratio:", min_value=0.0, step=0.1)
    
        
    liver_disease_result = ""

    if st.button("Liver Disease Test Result"):
        # Validate inputs
        if any([
            age == 0, 
            total_bilirubin == 0.0, 
            direct_bilirubin == 0.0, 
            alkaline_phosphotase == 0, 
            Total_Protiens == 0.0, 
            albumin_globulin_ratio == 0.0
        ]):
            st.error("Please enter valid inputs in all fields!")
        else:
            # Prepare input for prediction
            user_input = [[
                age, 
                total_bilirubin, 
                direct_bilirubin, 
                alkaline_phosphotase, 
                Total_Protiens, 
                albumin_globulin_ratio
            ]]

            # Make prediction
            prediction = liver_disease_model.predict(user_input)
            st.write("Prediction Probabilities:", liver_disease_model.predict_proba(user_input))  # Debugging

            # Interpret result
            if prediction[0] == 1:
                liver_disease_result = "The person has liver disease"
            else:
                liver_disease_result = "The person does not have liver disease"
    
    st.success(liver_disease_result)
