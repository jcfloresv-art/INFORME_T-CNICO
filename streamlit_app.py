import streamlit as st

st.set_page_config(page_title="SONOAMBIENTAL", page_icon="🔊", layout="wide")
APP_URL = "https://jcfloresv-art.github.io/INFORME_T-CNICO/"

st.title("SONOAMBIENTAL")
st.caption("Sistema de monitoreo y evaluación de ruido ambiental")
st.link_button("Abrir aplicación original en otra pestaña", APP_URL)
st.iframe(APP_URL, height=1050)
st.caption("La interfaz acústica y sus cálculos se ejecutan en la aplicación original de GitHub Pages. Los datos guardados dependen del almacenamiento del navegador; utiliza una copia de seguridad JSON cuando corresponda.")
