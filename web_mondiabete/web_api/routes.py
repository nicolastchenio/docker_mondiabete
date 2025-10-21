from flask import render_template, request
import requests
import os
from web_api import web_api

# URL de ton API REST existante
# API_URL = "http://127.0.0.1:5000/predict"
API_URL = os.getenv("API_URL", "http://127.0.0.1:5000/predict")

@web_api.route('/')
def index():
    """Page d'accueil avec le formulaire."""
    return render_template('index.html')


@web_api.route('/predict_form', methods=['POST'])
def predict_form():
    """Envoie les données à ton API et affiche le résultat."""
    try:
        age_raw = request.form.get("age", "").strip()
        gender = request.form.get("gender", "").lower()

        # Validation locale
        if age_raw == "":
            return render_template('index.html', error="Veuillez renseigner l'âge.")
        try:
            age = float(age_raw)
        except ValueError:
            return render_template('index.html', error="L'âge doit être un nombre.")
        if age < 0:
            return render_template('index.html', error="L'âge doit être positif.")
        if gender not in ["male", "female"]:
            return render_template('index.html', error="Le genre doit être 'male' ou 'female'.")

        # Envoi vers ton API existante
        payload = {"age": age, "gender": gender}
        response = requests.post(API_URL, json=payload, timeout=5)

        # Vérification de la réponse
        if response.status_code != 200:
            return render_template('index.html', error=f"Erreur API ({response.status_code}) : {response.text}")

        result = response.json()
        prediction = result.get("prediction")
        probability = result.get("probability")

        # decision = "🟢 Risque Élevé" if prediction == 1 else "🔵 Risque Faible"
        decision = "🟢 Risque Élevé" if prediction == 1 and probability >= 0.8 else "🔵 Risque Faible"

        return render_template('index.html', result=result, decision=decision)

    except requests.exceptions.RequestException as e:
        return render_template('index.html', error=f"Impossible de contacter l'API : {str(e)}")
    except Exception as e:
        return render_template('index.html', error=f"Erreur interne : {str(e)}")
