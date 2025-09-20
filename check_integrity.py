#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de vérification de l'intégrité du projet Archive Platform
Vérifie que tous les fichiers nécessaires sont présents et valides
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """Vérifier qu'un fichier existe"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"✅ {description}: {filepath} ({size} bytes)")
        return True
    else:
        print(f"❌ {description}: {filepath} - MANQUANT")
        return False

def check_directory_exists(dirpath, description):
    """Vérifier qu'un répertoire existe"""
    if os.path.isdir(dirpath):
        files_count = len(list(Path(dirpath).rglob('*')))
        print(f"✅ {description}: {dirpath} ({files_count} éléments)")
        return True
    else:
        print(f"❌ {description}: {dirpath} - MANQUANT")
        return False

def check_python_syntax(filepath):
    """Vérifier la syntaxe Python d'un fichier"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            compile(f.read(), filepath, 'exec')
        return True
    except SyntaxError as e:
        print(f"    ⚠️  Erreur syntaxe ligne {e.lineno}: {e.msg}")
        return False
    except Exception as e:
        print(f"    ⚠️  Erreur: {e}")
        return False

def verify_project_integrity():
    """Vérifier l'intégrité complète du projet"""
    print("🔍 Vérification de l'intégrité du projet Archive Platform")
    print("=" * 60)
    
    all_good = True
    
    # Fichiers Python principaux
    print("\n🐍 Fichiers Python:")
    python_files = [
        ('app.py', 'Application Flask principale'),
        ('config.py', 'Configuration avec secrets'),
        ('init_db.py', 'Script d\'initialisation DB'),
        ('start.py', 'Script de lancement'),
        ('QUICKSTART.py', 'Guide de démarrage')
    ]
    
    for filepath, description in python_files:
        if check_file_exists(filepath, description):
            if not check_python_syntax(filepath):
                all_good = False
        else:
            all_good = False
    
    # Templates HTML
    print("\n🎨 Templates HTML:")
    html_files = [
        ('templates/base.html', 'Template de base'),
        ('templates/index.html', 'Page d\'accueil'),
        ('templates/login.html', 'Page de connexion'),
        ('templates/register.html', 'Page d\'inscription'),
        ('templates/dashboard.html', 'Dashboard principal'),
        ('templates/vulnerabilities.html', 'Documentation sécurité')
    ]
    
    for filepath, description in html_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Fichiers CSS et JS
    print("\n🎨 Ressources statiques:")
    static_files = [
        ('static/css/style.css', 'Styles principaux'),
        ('static/css/vulnerabilities.css', 'Styles vulnérabilités'),
        ('static/js/app.js', 'JavaScript principal')
    ]
    
    for filepath, description in static_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Répertoires
    print("\n📁 Répertoires:")
    directories = [
        ('templates', 'Templates HTML'),
        ('static', 'Ressources statiques'),
        ('static/css', 'Feuilles de style'),
        ('static/js', 'Scripts JavaScript'),
        ('static/images', 'Images'),
        ('uploads', 'Fichiers uploadés')
    ]
    
    for dirpath, description in directories:
        if not check_directory_exists(dirpath, description):
            all_good = False
    
    # Fichiers de documentation
    print("\n📚 Documentation:")
    doc_files = [
        ('README.md', 'Documentation principale'),
        ('requirements.txt', 'Dépendances Python')
    ]
    
    for filepath, description in doc_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Vérification des vulnérabilités dans le code
    print("\n🔍 Vérification des vulnérabilités intentionnelles:")
    
    if os.path.exists('app.py'):
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
            
        vulnerabilities = [
            ('Injection SQL', "f\"SELECT", "Requêtes non paramétrées"),
            ('MD5 Hash', 'hashlib.md5', 'Hachage faible'),
            ('Secret hardcodé', 'super_secret_key', 'Clé secrète exposée'),
            ('Debug mode', 'debug=True', 'Mode debug activé'),
            ('Path traversal', 'file.filename', 'Nom de fichier non sécurisé')
        ]
        
        for vuln_name, pattern, description in vulnerabilities:
            if pattern in content:
                print(f"✅ {vuln_name}: {description} - PRÉSENT")
            else:
                print(f"❌ {vuln_name}: {description} - MANQUANT")
                all_good = False
    
    # Résultat final
    print("\n" + "=" * 60)
    if all_good:
        print("✅ 🎉 PROJET COMPLET ET VALIDE!")
        print("\n🚀 Étapes suivantes:")
        print("   1. python start.py        # Démarrage automatique")
        print("   2. python QUICKSTART.py   # Voir le guide")
        print("   3. Accéder à: http://localhost:5000")
        return True
    else:
        print("❌ ⚠️  PROJET INCOMPLET OU ENDOMMAGÉ")
        print("\n💡 Actions recommandées:")
        print("   1. Vérifier les fichiers manquants")
        print("   2. Re-télécharger le projet complet")
        print("   3. Vérifier les permissions de fichiers")
        return False

def show_project_info():
    """Afficher les informations du projet"""
    print("\n📊 Informations du projet:")
    print("=" * 40)
    
    # Taille totale
    total_size = 0
    file_count = 0
    
    for root, dirs, files in os.walk('.'):
        for file in files:
            if not file.startswith('.') and file != 'database.db':
                filepath = os.path.join(root, file)
                size = os.path.getsize(filepath)
                total_size += size
                file_count += 1
    
    print(f"📁 Nombre de fichiers: {file_count}")
    print(f"💾 Taille totale: {total_size / 1024:.1f} KB")
    
    # Statistiques par type
    extensions = {}
    for root, dirs, files in os.walk('.'):
        for file in files:
            if not file.startswith('.'):
                ext = os.path.splitext(file)[1] or 'sans extension'
                extensions[ext] = extensions.get(ext, 0) + 1
    
    print("\n📋 Répartition par type:")
    for ext, count in sorted(extensions.items()):
        print(f"   {ext}: {count} fichier(s)")

def main():
    """Fonction principale"""
    print("🔰 Archive Platform - Vérification d'Intégrité")
    print(f"📂 Répertoire: {os.getcwd()}")
    
    # Vérifier que nous sommes dans le bon répertoire
    if not os.path.exists('app.py'):
        print("❌ Erreur: Fichier app.py non trouvé")
        print("💡 Assurez-vous d'être dans le répertoire archive-platform/")
        sys.exit(1)
    
    # Lancer la vérification
    success = verify_project_integrity()
    
    # Afficher les infos supplémentaires
    show_project_info()
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())