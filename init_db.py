#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'initialisation de la base de données SQLite
Archive Platform - Plateforme éducative avec vulnérabilités intentionnelles

Auteur: MiniMax Agent
Date: 2025-09-21
"""

import sqlite3
import os
from datetime import datetime

def init_database():
    """Initialise la base de données SQLite avec les tables nécessaires"""
    print("🗃️ Initialisation de la base de données...")
    
    # Supprimer l'ancienne base si elle existe
    if os.path.exists('database.db'):
        os.remove('database.db')
        print("📁 Ancienne base de données supprimée")
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Table des utilisateurs
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✅ Table 'users' créée")
    
    # Table des fichiers
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            filename TEXT NOT NULL,
            original_name TEXT NOT NULL,
            file_path TEXT NOT NULL,
            file_size INTEGER,
            folder_id INTEGER,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Table 'files' créée")
    
    # Table des dossiers
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS folders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT NOT NULL,
            parent_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Table 'folders' créée")
    
    # Table des notes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT,
            folder_id INTEGER,
            user_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (folder_id) REFERENCES folders (id)
        )
    ''')
    print("✅ Table 'notes' créée")
    
    # Table des étiquettes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS labels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            color TEXT NOT NULL,
            user_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    print("✅ Table 'labels' créée")
    
    # Table de liaison dossiers-étiquettes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS folder_labels (
            folder_id INTEGER,
            label_id INTEGER,
            PRIMARY KEY (folder_id, label_id),
            FOREIGN KEY (folder_id) REFERENCES folders (id),
            FOREIGN KEY (label_id) REFERENCES labels (id)
        )
    ''')
    print("✅ Table 'folder_labels' créée")
    
    # Ajouter des données de test (optionnel)
    print("\n📊 Ajout de données de test...")
    
    # Utilisateur de test (mot de passe: 'test123' en MD5)
    import hashlib
    test_password = hashlib.md5('test123'.encode()).hexdigest()
    
    try:
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            ('admin', 'admin@example.com', test_password)
        )
        print("👤 Utilisateur de test créé: admin / test123")
    except sqlite3.IntegrityError:
        print("👤 Utilisateur de test déjà existant")
    
    conn.commit()
    conn.close()
    
    print("\n✅ Base de données initialisée avec succès!")
    print("📍 Fichier: database.db")
    
def verify_database():
    """Vérifie que la base de données est correctement créée"""
    print("\n🔍 Vérification de la base de données...")
    
    if not os.path.exists('database.db'):
        print("❌ Base de données non trouvée!")
        return False
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vérifier les tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    expected_tables = ['users', 'files', 'folders', 'notes', 'labels', 'folder_labels']
    existing_tables = [table[0] for table in tables]
    
    print(f"📋 Tables trouvées: {existing_tables}")
    
    for table in expected_tables:
        if table in existing_tables:
            print(f"✅ Table '{table}' présente")
        else:
            print(f"❌ Table '{table}' manquante")
            return False
    
    # Compter les utilisateurs
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    print(f"👥 Nombre d'utilisateurs: {user_count}")
    
    conn.close()
    return True

def main():
    """Fonction principale"""
    print("🔰 Archive Platform - Initialisation Base de Données")
    print("="*60)
    print("⚠️  Application éducative avec vulnérabilités intentionnelles")
    print("🎯 À des fins de formation en sécurité")
    print("="*60)
    print()
    
    try:
        init_database()
        if verify_database():
            print("\n🎉 Initialisation terminée avec succès!")
            print("\n📝 Étapes suivantes:")
            print("   1. Installer les dépendances: pip install -r requirements.txt")
            print("   2. Lancer l'application: python app.py")
            print("   3. Accéder à: http://localhost:5000")
            print("\n🔐 Compte de test: admin / test123")
        else:
            print("\n❌ Erreur lors de la vérification!")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())