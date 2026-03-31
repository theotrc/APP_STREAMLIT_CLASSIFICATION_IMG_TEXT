import streamlit as st
import requests
from dotenv import load_dotenv
import os 
import base64
import cv2
import numpy as np


load_dotenv(override=True)

API_URL = os.environ.get("API_URL")

st.set_page_config(page_title="Segmentation d'images", layout="centered")

st.title("Segmentation d'images")

st.markdown("Uploadez une image ci-dessous puis cliquez sur 'Envoyer' pour obtenir la segmentation depuis l'API.")

with st.form(key="predict_form"):
    uploaded_file = st.file_uploader("Sélectionnez une image", type=["jpg", "jpeg", "png", "bmp", "gif"])
    text = st.text_area("ajoutez une description", height=200)
    submitted = st.form_submit_button("Envoyer")


if submitted:
    if uploaded_file is None:
        st.warning("Veuillez sélectionner une image avant d'envoyer.")
    if text.strip() == "" or not text:
        st.warning("Veuillez ajouter une description avant d'envoyer.")
    if uploaded_file and text.strip():
        with st.spinner("Envoi de l'image et de la description à l'API..."):
            try:
                # Encoder l'image en base64
                image_base64 = base64.b64encode(uploaded_file.getvalue()).decode('utf-8')
                
                # Préparer le payload JSON
                payload = {
                    "image": image_base64,
                    "description": text.strip()
                }
                
                resp = requests.post(API_URL, json=payload)
                # resp = requests.get(API_URL)
                
                resp.raise_for_status()
                try:
                    data = resp.json()
                    print("API Response JSON:", data)
                except ValueError:
                    st.error("Réponse invalide de l'API (JSON attendu).")
                    st.write(resp.text)
                else:
                    st.success("Réponse reçue")
                    st.json(data)
                    st.image(uploaded_file, caption="Image envoyée")
            except requests.exceptions.RequestException as e:
                st.error(f"Erreur lors de l'appel à l'API: {e}")
                
                
                
                


