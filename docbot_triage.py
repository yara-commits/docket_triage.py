{\rtf1\ansi\ansicpg1252\cocoartf2865
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import streamlit as st\
\
# --- Welcome message ---\
st.title("\uc0\u55356 \u57317  ED Chest Pain Triage Prototype")\
st.markdown(\
    "\uc0\u55357 \u56395  **Welcome to our ED triage system. Please be calm. Everything will be fine. "\
    "Our system is here to help assess your symptoms quickly and safely.**"\
)\
\
# --- Reset Functionality ---\
def reset_form():\
    for key in st.session_state.keys():\
        st.session_state[key] = None\
\
if st.button("\uc0\u55357 \u56580  Reset Form"):\
    reset_form()\
    st.experimental_rerun()\
\
# --- Patient demographics ---\
st.header("\uc0\u55357 \u56420  Patient Information")\
age = st.number_input("Age", min_value=0, max_value=120, step=1, key="age")\
gender = st.radio("Gender", ["Male", "Female"], key="gender")\
diabetic = st.checkbox("Diabetic", key="diabetic")\
hypertensive = st.checkbox("Hypertensive", key="hypertensive")\
smoker = st.checkbox("Smoker", key="smoker")\
asthma = st.checkbox("Asthma", key="asthma")\
allergies = st.checkbox("Allergies", key="allergies")\
allergy_details = st.text_input("Please specify allergies", key="allergy_details") if allergies else ""\
medicine = st.text_input("Are you taking any regular medicine?", key="medicine")\
\
# --- Main symptom selection ---\
st.header("\uc0\u55358 \u56594  Main Symptom")\
main_symptom = st.radio(\
    "What is your main symptom?",\
    ["Chest Pain", "Fever", "Abdominal Pain", "Women + Bleeding", "Accident + Wound"],\
    key="main_symptom"\
)\
\
# --- Triage decision ---\
decision = None\
advice = ""\
\
# ---------------- FLOWCHARTS ----------------\
\
# 1. Chest Pain\
if main_symptom == "Chest Pain":\
    st.subheader("Chest Pain Assessment")\
    cp_pressure = st.checkbox("Is the chest pain pressure-like?", key="cp_pressure")\
    cp_breathing = st.checkbox("Does the pain increase with breathing or movement?", key="cp_breathing")\
    cp_duration = st.checkbox("Lasting more than 20 minutes?", key="cp_duration")\
    cp_radiating = st.checkbox("Radiating to arm, neck, or jaw?", key="cp_radiating")\
\
    if cp_pressure or cp_duration or cp_radiating:\
        decision = "\uc0\u55357 \u56628  RED FLAG"\
        advice = "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\
    else:\
        decision = "\uc0\u55357 \u57314  GREEN FLAG"\
        advice = "\uc0\u9989  Calm down. No immediate risk."\
\
# 2. Fever\
elif main_symptom == "Fever":\
    st.subheader("Fever Assessment")\
    temperature = st.number_input("\uc0\u55356 \u57121 \u65039  Body Temperature (\'b0C)", min_value=35.0, max_value=42.0, step=0.1, key="temp")\
    severe_thirst = st.checkbox("Severe thirst?", key="severe_thirst")\
    sore_throat = st.checkbox("Sore throat?", key="sore_throat")\
    headache = st.checkbox("Headache?", key="headache")\
    cough = st.checkbox("Cough?", key="cough")\
    muscle_ache = st.checkbox("Muscle ache?", key="muscle_ache")\
    heat_exposure = st.checkbox("Exposure to heat exhaustion?", key="heat_exposure")\
\
    if temperature >= 39 or severe_thirst or heat_exposure:\
        decision = "\uc0\u55357 \u56628  RED FLAG"\
        advice = "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\
    else:\
        decision = "\uc0\u55357 \u57314  GREEN FLAG"\
        advice = "\uc0\u9989  Calm down. No immediate risk."\
\
# 3. Abdominal Pain\
elif main_symptom == "Abdominal Pain":\
    st.subheader("Abdominal Pain Assessment")\
    severe_pain = st.checkbox("Severe abdominal pain?", key="ab_severe_pain")\
    vomiting = st.checkbox("Vomiting?", key="vomiting")\
    blood_stool = st.checkbox("Blood in stool?", key="blood_stool")\
    urine_burn = st.checkbox("Burning sensation in urine?", key="urine_burn")\
    urine_difficulty = st.checkbox("Difficulty or inability to urinate?", key="urine_difficulty")\
    bad_food = st.checkbox("History of eating untrusted food?", key="bad_food")\
\
    if severe_pain or vomiting or blood_stool or urine_difficulty:\
        decision = "\uc0\u55357 \u56628  RED FLAG"\
        advice = "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\
    else:\
        decision = "\uc0\u55357 \u57314  GREEN FLAG"\
        advice = "\uc0\u9989  Calm down. No immediate risk."\
\
# 4. Women + Bleeding\
elif main_symptom == "Women + Bleeding":\
    st.subheader("Women + Bleeding Assessment")\
    pregnant = st.checkbox("Are you pregnant?", key="pregnant")\
    heavy_bleeding = st.checkbox("Heavy bleeding?", key="heavy_bleeding")\
    dizziness = st.checkbox("Dizziness or fainting?", key="dizziness")\
    severe_pain = st.checkbox("Severe abdominal pain?", key="women_severe_pain")\
\
    if pregnant or heavy_bleeding or dizziness or severe_pain:\
        decision = "\uc0\u55357 \u56628  RED FLAG"\
        advice = "\uc0\u55357 \u57000  You need urgent evaluation in the Emergency Department."\
    else:\
        decision = "\uc0\u55357 \u57314  GREEN FLAG"\
        advice = "\uc0\u9989  Calm down. No immediate risk."\
\
# 5. Accident + Wound\
elif main_symptom == "Accident + Wound":\
    st.subheader("Accident + Wound Assessment")\
    fracture = st.checkbox("Suspected fracture?", key="fracture")\
    bleeding = st.checkbox("Active bleeding?", key="active_bleeding")\
    unconscious = st.checkbox("Unconscious?", key="unconscious")\
    severe_pain = st.checkbox("Severe pain?", key="acc_severe_pain")\
\
    if fracture or bleeding or unconscious or severe_pain:\
        decision = "\uc0\u55357 \u56628  RED FLAG"\
        advice = "\uc0\u55357 \u57000  Please visit **Block B2**. Your token number is **2907**. There are **2 patients waiting**."\
    else:\
        decision = "\uc0\u55357 \u57314  GREEN FLAG"\
        advice = "\uc0\u9989  Calm down. No immediate risk."\
\
# ---------------- Show Result ----------------\
if decision:\
    st.subheader("\uc0\u55357 \u56522  Triage Result")\
    if "RED" in decision:\
        st.error(f"\{decision\}\\n\\n\{advice\}")\
    else:\
        st.success(f"\{decision\}\\n\\n\{advice\}")\
}