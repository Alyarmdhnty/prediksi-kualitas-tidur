import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Prediksi Kualitas Tidur", page_icon="😴")
st.title("Prediksi Kualitas Tidur")
st.write("Masukkan data gaya hidup kamu untuk memprediksi skor kualitas tidur (skala 1–10).")

model = joblib.load('model.pkl')

col1, col2 = st.columns(2)
with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Usia (tahun)", min_value=15, max_value=90, value=25)
    occupation = st.selectbox("Pekerjaan", [
        "Software Engineer", "Doctor", "Sales Representative", "Teacher",
        "Nurse", "Engineer", "Accountant", "Scientist", "Lawyer",
        "Salesperson", "Manager"
    ])
    sleep_duration = st.slider("Durasi Tidur (jam/hari)", 3.0, 12.0, 7.0, 0.1)
    physical_activity = st.slider("Aktivitas Fisik (menit/hari)", 0, 150, 45)
    stress_level = st.slider("Tingkat Stres (1–10)", 1, 10, 5)

with col2:
    bmi_category = st.selectbox("Kategori BMI", ["Normal", "Overweight", "Obese"])
    heart_rate = st.number_input("Detak Jantung Istirahat (bpm)", min_value=40, max_value=130, value=72)
    daily_steps = st.number_input("Langkah Harian", min_value=0, max_value=25000, value=6000, step=500)
    sleep_disorder = st.selectbox("Gangguan Tidur", ["None", "Insomnia", "Sleep Apnea"])
    systolic = st.number_input("Tekanan Darah Sistolik (atas)", min_value=80, max_value=200, value=120)
    diastolic = st.number_input("Tekanan Darah Diastolik (bawah)", min_value=50, max_value=130, value=80)

if st.button("Prediksi Kualitas Tidur", type="primary"):
    input_df = pd.DataFrame([{
        'Gender': gender,
        'Age': age,
        'Occupation': occupation,
        'Sleep Duration': sleep_duration,
        'Physical Activity Level': physical_activity,
        'Stress Level': stress_level,
        'BMI Category': bmi_category,
        'Heart Rate': heart_rate,
        'Daily Steps': daily_steps,
        'Sleep Disorder': sleep_disorder,
        'Systolic': systolic,
        'Diastolic': diastolic
    }])
    pred = model.predict(input_df)[0]
    skor = max(1.0, min(10.0, pred))
    st.success(f"Estimasi Kualitas Tidur: **{skor:.2f} / 10**")
