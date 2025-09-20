#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de lancement pour Archive Platform
Application Flask avec vulnérabilités intentionnelles pour la formation en sécurité

Usage: python start.py

Auteur: MiniMax Agent
Date: 2025-09-21
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def check_python_version():
    """Vérifier la version de Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Erreur: Python 3.8 ou supérieur requis")
        print(f"Version actuelle: Python {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} détecté")
    return True

def install_dependencies():
    """Installer les dépendances"""
    print("📦 Vérification des dépendances...")
    
    try:
        import flask
        print("✅ Flask déjà installé")
        return True
    except ImportError:
        pass
    
    print("📦 Installation des dépendances...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            "Flask==2.0.3", "Werkzeug==2.0.3", "Jinja2==3.0.3"
        ])
        print("✅ Dépendances installées")
        return True
    except Exception as e:
        print(f"❌ Erreur installation: {e}")
        print("\n💡 Essayez manuellement:")
        print("   pip install Flask==2.0.3 Werkzeug==2.0.3 Jinja2==3.0.3")
        return False

def setup_directories():
    """Créer les répertoires nécessaires"""
    print("📁 Vérification des répertoires...")
    
    directories = ['uploads', 'static/images']
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    print("✅ Répertoires prêts")

def init_database():
    """Initialiser la base de données"""
    print("🗃️ Vérification de la base de données...")
    
    if os.path.exists('database.db'):
        print("✅ Base de données déjà existante")
        return True
    
    print("🗃️ Initialisation de la base de données...")
    try:
        result = subprocess.run([sys.executable, "init_db.py"], 
                               capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Base de données initialisée")
            return True
        else:
            print(f"❌ Erreur initialisation: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False

def get_local_ip():
    """Obtenir l'adresse IP locale"""
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def print_banner():
    """Afficher la bannière de démarrage"""
    local_ip = get_local_ip()
    
    print("")
    print("=" * 70)
    print("  💼 ARCHIVE PLATFORM - PLATEFORME ÉDUCATIVE")
    print("  ⚠️  CONTIENT DES VULNÉRABILITÉS INTENTIONNELLES")
    print("  🎯 À des fins de formation en sécurité informatique")
    print("=" * 70)
    print("")
    print("🌐 Accès local:")
    print(f"   • http://localhost:5000")
    print(f"   • http://127.0.0.1:5000")
    if local_ip != "localhost":
        print(f"   • http://{local_ip}:5000 (réseau local)")
    print("")
    print("📚 Pages importantes:")
    print("   • Interface principale: /")
    print("   • Documentation vulnérabilités: /vulnerabilities")
    print("   • Connexion: /login")
    print("")
    print("🔐 Compte de test:")
    print("   • Utilisateur: admin")
    print("   • Mot de passe: test123")
    print("")
    print("🔍 Types de vulnérabilités intégrées:")
    print("   • Injection SQL (CRITIQUE)")
    print("   • Cross-Site Scripting - XSS (ÉLEVÉ)")
    print("   • Path Traversal (MOYEN)")
    print("   • Secrets hardcodés (CRITIQUE)")
    print("   • Dépendances obsolètes (CRITIQUE)")
    print("   • Configuration non sécurisée (MOYEN)")
    print("")
    print("=" * 70)
    print("🚨 RAPPEL: Usage éducatif uniquement - Ne pas utiliser en production")
    print("=" * 70)
    print("")

def run_application():
    """Lancer l'application Flask"""
    print("🚀 Lancement du serveur Flask...")
    
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Serveur arrêté par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur serveur: {e}")
        print("\n💡 Vérifiez que:")
        print("   1. Les dépendances sont installées")
        print("   2. Le port 5000 n'est pas utilisé")
        print("   3. Le fichier app.py est présent")
        return False
    
    return True

def main():
    """Fonction principale"""
    print("🔰 Archive Platform - Démarrage")
    print(f"💻 Système: {platform.system()} {platform.release()}")
    print()
    
    # Vérifications préalables
    if not check_python_version():
        sys.exit(1)
    
    if not install_dependencies():
        sys.exit(1)
    
    setup_directories()
    
    if not init_database():
        print("❌ Impossible d'initialiser la base de données")
        print("💡 Essayez: python init_db.py")
        sys.exit(1)
    
    print("\n✅ Préparation terminée!")
    
    # Afficher les informations de démarrage
    print_banner()
    
    # Lancer l'application
    if not run_application():
        sys.exit(1)

if __name__ == "__main__":
    main()