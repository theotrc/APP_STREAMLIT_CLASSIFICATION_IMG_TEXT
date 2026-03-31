# Application Streamlit — Segmentation d'images

Cette petite application Streamlit permet d'envoyer des images à l'API `http://127.0.0.1:8000/predict` et de retourner la segmentation de ces images.

## Installation

Ouvrez un terminal (PowerShell recommandé) à la racine du projet puis :

```powershell
pip install -r requirements.txt
```

## Lancer l'application

```powershell
streamlit run app.py
```

## Remarques

- L'API doit être accessible à l'adresse `http://127.0.0.1:8000/predict` et accepter des images.
