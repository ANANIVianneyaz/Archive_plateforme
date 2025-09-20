#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Archive Platform - Plateforme d'archive web avec vulnérabilités intentionnelles
Développé à des fins éducatives pour la formation en sécurité informatique

Cette application contient VOLONTAIREMENT des vulnérabilités de sécurité.
NE PAS utiliser en production.

Auteur: MiniMax Agent
Date: 2025-09-21
"""

import os
import sys
import subprocess

def check_requirements():
    """Vérifier et installer les dépendances"""
    print("🔍 Vérification des dépendances...")
    
    try:
        import flask
        print("✅ Flask déjà installé")
    except ImportError:
        print("📦 Installation des dépendances...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dépendances installées")

def setup_database():
    """Initialiser la base de données"""
    print("🗄️ Initialisation de la base de données...")
    
    from app import init_db
    init_db()
    print("✅ Base de données initialisée")

def create_directories():
    """Créer les répertoires nécessaires"""
    print("📁 Création des répertoires...")
    
    directories = ['uploads', 'static/images']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print("✅ Répertoires créés")

def run_application():
    """Lancer l'application"""
    print("🚀 Lancement de l'application...")
    print("")
    print("" + "="*60)
    print("  ARCHIVE PLATFORM - PLATEFORME EDUCATIVE")
    print("  ⚠️  CONTIENT DES VULNÉRABILITÉS INTENTIONNELLES")
    print("  🎯 À des fins de formation en sécurité")
    print("" + "="*60)
    print("")
    print("🌐 Application disponible sur: http://localhost:5000")
    print("📚 Documentation des vulnérabilités: http://localhost:5000/vulnerabilities")
    print("")
    print("💡 Fonctionnalités:")
    print("   • Inscription/Connexion utilisateur")
    print("   • Upload et gestion de fichiers")
    print("   • Création de dossiers")
    print("   • Recherche de fichiers")
    print("   • Interface moderne et responsive")
    print("")
    print("🔒 Vulnérabilités intégrées:")
    print("   • Injection SQL")
    print("   • Cross-Site Scripting (XSS)")
    print("   • Path Traversal")
    print("   • Secrets hardcodés")
    print("   • Dépendances obsolètes")
    print("   • Configuration non sécurisée")
    print("")
    print("" + "="*60)
    print("")
    
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == "__main__":
    print("🔰 Archive Platform - Setup")
    print("")
    
    try:
        check_requirements()
        create_directories()
        setup_database()
        print("")
        print("✅ Installation terminée avec succès!")
        print("")
        run_application()
    except KeyboardInterrupt:
        print("\n👋 Application arrêtée par l'utilisateur")
    except Exception as e:
        print(f"❌ Erreur: {e}")
        sys.exit(1)