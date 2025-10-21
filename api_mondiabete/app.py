from flask import Flask, request, jsonify
import joblib
import pandas as pd

# --- Initialisation de l'application Flask --
app = Flask(__name__)

# --- Chargement du modèle entraîné ---
model = joblib.load("models/model1.pkl")
print("Modèle chargé avec succès !")

# --- Route de test (pour vérifier que l'API tourne) ---
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "OK", "message": "API is running!"})

# --- Route de prédiction ---
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # 1) Récupération du JSON envoyé par le client
        data = request.get_json()

       # Validation des champs
        if "age" not in data or "gender" not in data:
            return jsonify({"error": "Les champs 'age' et 'gender' sont requis."}), 400

        # Vérification du type et de la valeur
        if not isinstance(data["age"], (int, float)) or data["age"] < 0:
            return jsonify({"error": "L'âge doit être un nombre positif."}), 400

        if data["gender"].lower() not in ["male", "female"]:
            return jsonify({"error": "Le genre doit être 'male' ou 'female'."}), 400

        # 2) Transformation des données en DataFrame
        input_data = pd.DataFrame([data])

        # 3) Encodage des variables catégorielles (comme lors de l'entraînement)
        input_data = pd.get_dummies(input_data)

        # Le modèle a été entraîné avec certaines colonnes précises
        # (on s'assure que la DataFrame ait les mêmes colonnes)
        expected_features = model.feature_names_in_
        for col in expected_features:
            if col not in input_data.columns:
                input_data[col] = 0
        input_data = input_data[expected_features]

        # 4) Prédiction
        prediction = model.predict(input_data)[0]
        proba = model.predict_proba(input_data)[0][1]  # probabilité classe 1

        # 5)Construction de la réponse JSON
        result = {
            "prediction": int(prediction),
            "probability": float(round(proba, 4))
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5000)