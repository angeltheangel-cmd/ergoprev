import streamlit as st
import numpy as np
from PIL import Image
from ergonomics import analyze_posture, draw_landmarks
from report import build_pdf

st.title("Evaluación Ergonómica SIN OpenCV")

uploaded = st.file_uploader("Sube una foto", type=["jpg","jpeg","png"])
if uploaded:
    img = Image.open(uploaded).convert('RGB')
    arr = np.array(img)
    result = analyze_posture(arr)
    if result['kp'] is None:
        st.error("No se detectó persona.")
    else:
        st.image(draw_landmarks(arr, result['kp']), caption='Puntos detectados')
        pdf = build_pdf(arr, result['kp'], result['metrics'])
        st.download_button("Descargar informe", data=pdf, file_name='informe.pdf')
