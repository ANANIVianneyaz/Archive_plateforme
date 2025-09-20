#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guide de Démarrage Rapide - Archive Platform

Ce script fournit des instructions simples pour lancer l'application.
"""

def print_instructions():
    print("""
🚀 GUIDE DE DÉMARRAGE RAPIDE - ARCHIVE PLATFORM
=================================================

⚠️  ATTENTION: Application éducative avec vulnérabilités intentionnelles
🎯 Objectif: Formation en sécurité informatique

📅 OPTION 1: Démarrage automatique (recommandé)
-----------------------------------------------
$ python start.py

🔧 OPTION 2: Démarrage manuel
-----------------------------
1. Installer les dépendances:
   $ pip install -r requirements.txt

2. Initialiser la base de données:
   $ python init_db.py

3. Lancer l'application:
   $ python app.py

🌐 ACCÈS
--------
• Application: http://localhost:5000
• Documentation: http://localhost:5000/vulnerabilities

🔐 COMPTE DE TEST
-----------------
• Utilisateur: admin
• Mot de passe: test123

🔍 VULNÉRABILITÉS INTÉGRÉES
---------------------------
• Injection SQL (CRITIQUE)
• XSS - Cross-Site Scripting (ÉLEVÉ)
• Path Traversal (MOYEN)
• Secrets hardcodés (CRITIQUE)
• Dépendances obsolètes (CRITIQUE)
• Configuration non sécurisée (MOYEN)

📚 RESSOURCES
-----------
• README.md: Documentation complète
• /vulnerabilities: Guide des vulnérabilités
• Code source: Exemples de code vulnérable

🚨 IMPORTANT
-----------
⛔ Usage éducatif uniquement
🔒 Ne pas utiliser en production
🌐 Utiliser uniquement sur réseau local sécurisé

=================================================
""")

if __name__ == "__main__":
    print_instructions()