# Image de base
FROM python:3.13

# Répertoire de travail dans le conteneur
WORKDIR /app

# Copie des fichiers
COPY . /app

# Installation des dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Port exposé par ton API Flask
EXPOSE 5000

# Commande de démarrage
CMD ["python", "app.py"]