# Image de base Python légère (3.9 pour compatibilité avec PyYAML 5.4.1)
FROM python:3.9-slim

# Définir le répertoire de travail
WORKDIR /app

# Copier le fichier requirements.txt
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Copier tous les fichiers de l'application
COPY . .

# Créer le dossier uploads s'il n'existe pas
RUN mkdir -p uploads

# Initialiser la base de données
RUN python init_db.py

# Exposer le port 5000
EXPOSE 5000

# Variables d'environnement
ENV FLASK_APP=app.py
ENV FLASK_ENV=development

# Commande pour lancer l'application
CMD ["python", "app.py"]