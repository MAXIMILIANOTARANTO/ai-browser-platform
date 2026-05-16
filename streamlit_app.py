import streamlit as st
import requests

st.set_page_config(page_title="AI Browser Platform", layout="wide")
st.title("🌀 AI Browser Platform - Controlado por Grok")

st.sidebar.header("Acciones")
action_type = st.sidebar.selectbox("Tipo de acción", ["goto", "click", "fill", "get_content", "screenshot", "wait"])

if st.sidebar.button("Ejecutar"):
    # Lógica simple para demo
    st.sidebar.success("Acción enviada a /action")