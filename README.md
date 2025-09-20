# Archive Platform - Plateforme Éducative de Sécurité

![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![Flask](https://img.shields.io/badge/flask-2.0.3-red.svg)
![Licence](https://img.shields.io/badge/licence-Éducatif-yellow.svg)

⚠️ **ATTENTION: Cette application contient VOLONTAIREMENT des vulnérabilités de sécurité à des fins éducatives. NE PAS utiliser en production.**

## 🎯 Objectif

Archive Platform est une application web similaire à Google Drive conçue spécifiquement pour la formation en sécurité informatique. Elle intègre de manière intentionnelle diverses vulnérabilités de sécurité pour permettre aux étudiants et professionnels de la sécurité de les identifier et comprendre leurs impacts.

## 🚀 Installation Locale

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation Rapide

1. **Cloner ou télécharger le projet**
```bash
cd archive-platform/
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Initialiser la base de données**
```bash
python init_db.py
```

4. **Lancer l'application**
```bash
python app.py
```

5. **Accéder à l'application**
   - **Interface principale**: http://localhost:5000
   - **Documentation vulnérabilités**: http://localhost:5000/vulnerabilities

### Compte de Test
- **Nom d'utilisateur**: `admin`
- **Mot de passe**: `test123`

## 🔐 Vulnérabilités Intentionnelles

### SAST (Static Application Security Testing)

#### 1. Injection SQL 🔴 CRITIQUE
- **Localisation**: `app.py` lignes 64, 44, 106, 142, 162 + nouvelles routes de suppression et notes
- **Description**: Requêtes SQL non paramétrées
- **Nouvelles vulnérabilités**:
  - Routes de suppression `/delete_file/<id>` et `/delete_folder/<id>`
  - Création/édition de notes avec injection SQL
  - Gestion des étiquettes sans paramétrage
- **Exemple vulnérable**:
```python
query = f"DELETE FROM files WHERE id = {file_id}"
query = f"INSERT INTO notes (title, content, folder_id, user_id) VALUES ('{title}', '{content}', {folder_id}, {user_id})"
```
- **Impact**: Exécution de code SQL arbitraire, suppression de données, accès aux données

#### 2. Cross-Site Scripting (XSS) 🔴 CRITIQUE
- **Localisation**: Affichage des notes avec `|safe`, champs `folder_name`, `filename`
- **Description**: Validation insuffisante et affichage non échappé
- **Nouvelles vulnérabilités**:
  - Titre et contenu des notes affichés sans échappement
  - Noms d'étiquettes non validés
- **Code vulnérable**:
```html
<h4 class="note-title">{{ note[1]|safe }}</h4>
<div class="note-content">{{ note[2]|safe }}</div>
```
- **Impact**: Exécution de scripts malveillants, vol de sessions, manipulation du DOM

#### 3. Insecure Direct Object Reference (IDOR) 🟠 ÉLEVÉ
- **Localisation**: Routes de suppression et d'édition
- **Description**: Pas de vérification de propriétaire avant suppression
- **Nouvelles vulnérabilités**:
  - Suppression de fichiers/dossiers d'autres utilisateurs
  - Édition/suppression de notes sans vérification
  - Gestion d'étiquettes entre utilisateurs
- **Impact**: Accès et modification de données d'autres utilisateurs

#### 3. Path Traversal 🟡 MOYEN
- **Localisation**: Fonctions `upload_file()` et `download_file()`
- **Description**: Pas d'utilisation de `secure_filename()`
- **Code vulnérable**:
```python
filename = file.filename  # Pas de secure_filename!
```
- **Impact**: Accès à des fichiers système sensibles

#### 4. Hachage Faible (MD5) 🟡 MOYEN
- **Localisation**: Gestion des mots de passe
- **Code vulnérable**:
```python
password_hash = hashlib.md5(password.encode()).hexdigest()
```
- **Impact**: Facilité de cracking par rainbow tables

### SCA (Software Composition Analysis)

#### 5. Dépendances Obsolètes 🔴 CRITIQUE
Le fichier `requirements.txt` utilise intentionnellement des versions avec CVE connus :
- Flask 2.0.3 - Vulnérabilités connues
- Werkzeug 2.0.3 - Mode debug exposé
- Jinja2 3.0.3 - Template injection potential
- Pillow 8.3.2 - CVE-2021-34552
- PyYAML 5.4.1 - CVE-2020-14343

### Gestion des Secrets

#### 6. Secrets Hardcodés 🔴 CRITIQUE
- **Localisation**: `app.py` et `config.py`
- **Exemples**:
```python
app.secret_key = 'super_secret_key_123_hardcoded'
API_TOKEN = 'sk-1234567890abcdef'
DATABASE_PASSWORD = 'admin123'
```
- **Impact**: Compromission complète de l'application

#### 7. Configuration Non Sécurisée 🟡 MOYEN
- **Description**: Mode debug activé en production
- **Code**: `app.run(debug=True)`
- **Impact**: Exposition d'informations sensibles en cas d'erreur

## 📁 Structure du Projet

```
archive-platform/
├── app.py                  # 🐍 Serveur Flask principal
├── config.py               # ⚙️ Configuration (avec secrets exposés)
├── requirements.txt        # 📦 Dépendances (versions vulnérables)
├── init_db.py             # 🗃️ Initialisation base de données
├── README.md              # 📖 Cette documentation
├── database.db            # 💾 Base SQLite (créée automatiquement)
├── templates/             # 🎨 Templates HTML
│   ├── base.html          # Template de base
│   ├── index.html         # Page d'accueil
│   ├── login.html         # Connexion
│   ├── register.html      # Inscription
│   ├── dashboard.html     # Interface principale
│   └── vulnerabilities.html # Documentation sécurité
├── static/                # 🎨 Ressources statiques
│   ├── css/
│   │   ├── style.css      # Styles principaux
│   │   └── vulnerabilities.css # Styles documentation
│   ├── js/
│   │   └── app.js         # JavaScript interactif
│   └── images/            # Images (vide initialement)
└── uploads/               # 📁 Fichiers uploadés (vide initialement)
```

## 🎨 Fonctionnalités Interface

### Design Moderne
- **Style**: Interface professionnelle similaire à Google Drive
- **Couleurs**: Palette neutre avec accents bleus/verts
- **Typographie**: Font Inter pour une lisibilité optimale
- **Responsive**: Adaptation automatique à tous les écrans
- **Icônes**: Font Awesome 6 pour une iconographie cohérente

### Fonctionnalités UX
- ✅ Système d'inscription/connexion utilisateur
- ✅ Dashboard principal pour gérer les archives
- ✅ Upload de fichiers par glisser-déposer
- ✅ Création et organisation de dossiers
- ✅ Recherche de fichiers en temps réel
- ✅ Interface de navigation intuitive
- ✅ Modales pour actions rapides
- ✅ Notifications toast pour feedbacks
- ✅ Animations fluides

## 🎆 Nouvelles Fonctionnalités (Version 2.0)

### 1. 🗑️ Fonction de Suppression
- **Description**: Suppression de fichiers et dossiers avec leurs contenus
- **Fonctionnalités**:
  - Suppression physique des fichiers du système
  - Suppression cascadée (dossier + fichiers + notes + étiquettes)
  - Confirmations utilisateur avant suppression
- **Vulnérabilités**:
  - Injection SQL dans les requêtes de suppression
  - IDOR permettant la suppression de données d'autres utilisateurs

### 2. 📝 Système de Notes Texte
- **Description**: Création et gestion de notes textuelles dans les dossiers
- **Fonctionnalités**:
  - Création de notes avec titre et contenu
  - Édition et suppression de notes existantes
  - Organisation des notes par dossier
  - Interface d'édition intuitive
- **Vulnérabilités**:
  - XSS dans les champs titre et contenu (affichage avec `|safe`)
  - Injection SQL dans la création/édition
  - Pas de vérification de propriétaire pour l'édition

### 3. 🏷️ Système d'Étiquettes pour Dossiers
- **Description**: Organisation des dossiers avec des étiquettes colorées
- **Fonctionnalités**:
  - Création d'étiquettes avec nom et couleur personnalisée
  - Attribution d'étiquettes multiples aux dossiers
  - Interface de gestion des étiquettes
  - Affichage visuel avec badges colorés
- **Vulnérabilités**:
  - Validation insuffisante des couleurs (pas de vérification format hex)
  - Pas de limite sur la longueur des noms
  - Injection SQL dans la création d'étiquettes
  - Pas de vérification de propriété des dossiers/étiquettes

### 4. 🌙 Basculement Thème Sombre/Clair
- **Description**: Interface adaptive avec support thème sombre
- **Fonctionnalités**:
  - Bouton de basculement dans la navbar
  - Sauvegarde de la préférence dans localStorage
  - Transitions fluides entre thèmes (0.3s)
  - Adaptation de tous les composants UI
- **Design**:
  - Thème clair: fond blanc, texte sombre, accents bleus
  - Thème sombre: fond #1a1a1a, texte #e4e4e4, accents #3b82f6
  - Variables CSS pour gestion centralisée des couleurs

### Améliorations Techniques
- **Base de données**: 4 nouvelles tables (notes, labels, folder_labels)
- **Routes backend**: 10+ nouvelles routes pour les fonctionnalités
- **Frontend**: Gestionnaires JavaScript pour chaque fonctionnalité
- **UI/UX**: Nouvelles modales, animations, et composants

## 🧪 Tests et Exploitation

### Exercices Suggérés

1. **Audit de Sécurité**
   - Identifier toutes les vulnérabilités présentes (anciennes + nouvelles)
   - Analyser le code source pour comprendre les failles
   - Documenter les impacts potentiels

2. **Tests d'Intrusion - Fonctionnalités Existantes**
   - Tenter une injection SQL sur la page de connexion
   - Essayer du XSS dans les noms de dossiers
   - Tester le path traversal dans l'upload de fichiers

3. **Tests d'Intrusion - Nouvelles Fonctionnalités**
   - **Injection SQL dans les notes**: Tester `title=' OR '1'='1' --`
   - **XSS dans les notes**: Insérer `<script>alert('XSS')</script>` dans le titre/contenu
   - **IDOR sur suppression**: Essayer de supprimer un fichier d'un autre utilisateur
   - **Injection SQL étiquettes**: Tester des caractères spéciaux dans le nom
   - **Validation couleurs**: Tester des valeurs non-hex comme `javascript:alert(1)`

4. **Analyse des Dépendances**
   - Utiliser des outils comme `safety` pour identifier les CVE
   - Analyser l'impact des versions obsolètes

5. **Recherche de Secrets**
   - Scanner le code pour trouver les secrets hardcodés
   - Analyser l'impact de l'exposition des clés API

### Commandes Utiles pour les Tests

```bash
# Analyse des dépendances
pip install safety
safety check

# Scan des secrets (nécessite installation)
pip install detect-secrets
detect-secrets scan .

# Test de sécurité basique
curl -X POST http://localhost:5000/login \
  -d "username=admin' OR '1'='1&password=test" \
  -H "Content-Type: application/x-www-form-urlencoded"
```

## 🛡️ Recommandations de Correction

### Injection SQL
```python
# ❌ Vulnérable
query = f"SELECT * FROM users WHERE username = '{username}'"

# ✅ Sécurisé
cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
```

### XSS
```python
# ✅ Utiliser l'échappement automatique de Jinja2
from markupsafe import escape
clean_input = escape(user_input)
```

### Path Traversal
```python
# ❌ Vulnérable
filename = file.filename

# ✅ Sécurisé
from werkzeug.utils import secure_filename
filename = secure_filename(file.filename)
```

### Hachage Sécurisé
```python
# ❌ Vulnérable
password_hash = hashlib.md5(password.encode()).hexdigest()

# ✅ Sécurisé
from werkzeug.security import generate_password_hash, check_password_hash
password_hash = generate_password_hash(password)
```

### Gestion des Secrets
```python
# ✅ Utiliser des variables d'environnement
import os
app.secret_key = os.environ.get('SECRET_KEY')
```

## 🚨 Avertissements Importants

1. **⛔ Usage Éducatif Uniquement**: Cette application ne doit JAMAIS être utilisée en production
2. **🔒 Environnement Isolé**: Utiliser uniquement dans un environnement de test sécurisé
3. **🚫 Données Sensibles**: Ne jamais utiliser de vraies données personnelles
4. **⚖️ Responsabilité**: L'utilisateur est responsable de l'usage qu'il fait de cette application
5. **🌐 Réseau Local**: Utiliser uniquement sur localhost ou réseau isolé

## 🆘 Dépannage

### Problèmes Courants

1. **Erreur d'importation Flask**
```bash
pip install --upgrade Flask==2.0.3
```

2. **Base de données corrompue**
```bash
rm database.db
python init_db.py
```

3. **Port 5000 occupé**
```bash
# Modifier le port dans app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

4. **Permissions dossier uploads**
```bash
chmod 755 uploads/
```

## 📚 Ressources Complémentaires

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security Guide](https://flask.palletsprojects.com/en/2.0.x/security/)
- [CVE Database](https://cve.mitre.org/)
- [SANS Secure Coding](https://www.sans.org/white-papers/2172/)
- [Python Security](https://python-security.readthedocs.io/)

## 👨‍💻 Informations Techniques

- **Version**: 2.0.0
- **Auteur**: MiniMax Agent
- **Date de création**: 2025-09-21
- **Dernière mise à jour**: 2025-09-21
- **Langage**: Python 3.8+
- **Framework**: Flask 2.0.3
- **Base de données**: SQLite
- **License**: Éducatif uniquement

### Nouveautés Version 2.0
- 🗑️ Fonction de suppression avec vulnérabilités IDOR et injection SQL
- 📝 Système de notes avec vulnérabilités XSS critiques
- 🏷️ Système d'étiquettes avec validation insuffisante
- 🌙 Thème sombre/clair avec transitions fluides
- 🐛 12+ nouvelles vulnérabilités à découvrir
- 🎨 Interface utilisateur améliorée et moderne

---

🎯 **Objectif pédagogique**: Sensibiliser aux vulnérabilités courantes et promouvoir les bonnes pratiques de sécurité en développement web.

⚠️ **Rappel**: Cette application est conçue exclusivement pour l'apprentissage. Toute utilisation malveillante est strictement interdite.