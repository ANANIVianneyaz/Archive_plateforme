# 🔴 TrustArchive - VERSION VULNÉRABLE

## ⚠️ AVERTISSEMENT

Cette version contient **VOLONTAIREMENT** des vulnérabilités de sécurité critiques. 

**NE JAMAIS UTILISER EN PRODUCTION !**

Cette version est destinée à des fins éducatives uniquement pour démontrer les différences de sécurité.

---

## 🎯 Objectif

Démontrer que **deux sites visuellement IDENTIQUES** peuvent avoir des niveaux de sécurité complètement **DIFFÉRENTS**.

### Concept de la Démonstration

```
🟢 TrustArchive-Enhanced     VS     🔴 TrustArchive-Vulnerable
   (Version Sécurisée)                (Version Vulnérable)

✅ Front-end IDENTIQUE              ✅ Front-end IDENTIQUE
✅ Design moderne Tailwind         ✅ Design moderne Tailwind  
✅ Animations et UX                ✅ Animations et UX
-----------------------------------
✅ Backend SÉCURISÉ                 ❌ Backend VULNÉRABLE
✅ Protection SQL Injection        ❌ Injection SQL possible
✅ Hachage bcrypt                  ❌ Hachage MD5 faible
✅ Validation des inputs           ❌ Pas de validation
✅ Path Traversal protégé          ❌ Path Traversal possible
✅ Secrets en variables d'env      ❌ Secrets hardcodés
```

---

## 🔥 VULNÉRABILITÉS PRÉSENTES

### 1. 🔴 Injection SQL (CRITIQUE)

**Localisation** : `app.py` - routes `register`, `login`, `create_folder`, `upload`, etc.

```python
# Code vulnérable
query = f"INSERT INTO users (username, email, password) VALUES ('{username}', '{email}', '{password_hash}')"
cursor.execute(query)
```

**Exploitation** : 
- Un attaquant peut injecter du code SQL dans les formulaires
- Exemple : `admin' OR '1'='1` comme username
- Conséquences : Accès non autorisé, suppression de données, exécution de code

### 2. 🔴 Hachage Faible MD5 (CRITIQUE)

**Localisation** : `app.py` - fonction `register` et `login`

```python
# Hachage faible
password_hash = hashlib.md5(password.encode()).hexdigest()
```

**Exploitation** :
- MD5 est cassé et rapide à brute-forcer
- Rainbow tables disponibles en ligne
- Conséquences : Tous les mots de passe peuvent être déchiffrés

### 3. 🔴 Secrets Hardcodés (CRITIQUE)

**Localisation** : `app.py` - début du fichier

```python
app.secret_key = 'super_secret_key_123_hardcoded'
API_TOKEN = 'sk-1234567890abcdef'
DATABASE_PASSWORD = 'admin123'
```

**Exploitation** :
- Secrets exposés dans le code source
- Accès complet à l'application
- Conséquences : Complète compromission du système

### 4. 🔴 Path Traversal (CRITIQUE)

**Localisation** : `app.py` - fonction `upload_file`

```python
# Pas de validation du nom de fichier
filename = file.filename  # Pas d'utilisation de secure_filename!
unique_filename = str(uuid.uuid4()) + '_' + filename
file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
file.save(file_path)
```

**Exploitation** :
- Fichier : `../../../../etc/passwd`
- Conséquences : Écriture de fichiers en dehors du dossier uploads, RCE possible

### 5. 🔴 XSS (Cross-Site Scripting) (HAUTE)

**Localisation** : Plusieurs routes - pas de validation des inputs

```python
# Pas de validation - XSS possible
folder_name = request.form['folder_name']
query = f"INSERT INTO folders (user_id, name, parent_id) VALUES ({user_id}, '{folder_name}', ...)"
```

**Exploitation** :
- Injection de JavaScript dans les noms de dossiers/notes
- Exemple : `<script>alert('XSS')</script>`
- Conséquences : Vol de session, redirection malveillante

### 6. 🔴 Pas de CSRF Protection (MOYENNE)

**Localisation** : Tous les formulaires

**Exploitation** :
- Attaques CSRF possibles sur toutes les actions
- Conséquences : Actions non autorisées au nom de l'utilisateur

### 7. 🔴 Information Disclosure (MOYENNE)

**Localisation** : Messages d'erreur, logs

**Exploitation** :
- Messages d'erreur détaillés exposés
- Conséquences : Informations sur la structure de la base, le système

---

## 📊 COMPARAISON AVEC VERSION SÉCURISÉE

| Aspect | Version Vulnérable 🔴 | Version Sécurisée 🟢 |
|--------|---------------------|--------------------|
| **Front-end** | Tailwind CSS moderne | Tailwind CSS moderne |
| **Design** | 🟢 Identique | 🟢 Identique |
| **UX** | 🟢 Identique | 🟢 Identique |
| **SQL Injection** | 🔴 Vulnérable | ✅ Protégé (Paramétrisé) |
| **Hachage** | 🔴 MD5 faible | ✅ bcrypt + salt |
| **Secrets** | 🔴 Hardcodés | ✅ Variables d'env |
| **Path Traversal** | 🔴 Vulnérable | ✅ `secure_filename()` |
| **XSS** | 🔴 Possible | ✅ Validation + escape |
| **CSRF** | 🔴 Pas de protection | ✅ CSRF tokens |
| **Logs** | 🔴 Verbeux | ✅ Sécurisés |

---

## 🎨 FRONT-END IDENTIQUE

### Points Communs
- ✅ **Tailwind CSS** pour le design moderne
- ✅ **Animations** fluides et particules
- ✅ **Dark mode** sans flash blanc
- ✅ **Grid responsive** : 4 cartes sur une ligne
- ✅ **Notifications** auto-dismiss
- ✅ **Glassmorphism** et effets modernes
- ✅ **Expérience utilisateur** identique

### Différence Unique
**AUCUNE** visible pour l'utilisateur final !

C'est exactement le but de la démo : montrer que l'apparence ne dit **RIEN** sur la sécurité.

---

## 🚀 COMMENT LANCER

### Installation

```bash
cd TrustArchive-Vulnerable
pip install -r requirements.txt
python init_db.py
python app.py
```

Ouvrir : `http://localhost:5000`

### Pour la Démonstration

#### Étape 1 : Lancer la version sécurisée
```bash
cd TrustArchive-Enhanced
python app.py  # Port 5000
```

#### Étape 2 : Lancer la version vulnérable (sur un autre port)
```bash
cd TrustArchive-Vulnerable
# Modifier app.py pour changer le port ou utiliser :
FLASK_RUN_PORT=5001 python app.py  # Port 5001
```

#### Étape 3 : Comparer
- Naviguer entre les deux versions
- Montrer qu'elles sont **visuellement identiques**
- Démontrer les vulnérabilités de la version vulnérable

---

## 🛡️ TESTS DE VULNÉRABILITÉS

### Test 1 : Injection SQL

**Connexion** :
- Username : `admin' OR '1'='1' --`
- Password : n'importe quoi

Résultat : **Connexion réussie sans mot de passe !**

### Test 2 : Path Traversal

**Upload** :
- Nom de fichier : `../../../../malicious.txt`

Résultat : **Fichier écrit en dehors du dossier uploads**

### Test 3 : XSS

**Créer un dossier** :
- Nom : `<script>alert('XSS')</script>`

Résultat : **JavaScript exécuté dans le navigateur**

---

## 📚 RESSOURCES PÉDAGOGIQUES

### Fichiers Importants

- **app.py** : Backend vulnérable avec commentaires explicatifs
- **templates/** : Front-end moderne identique à la version sécurisée
- **static/** : CSS/JS Tailwind identique

### Documentation

- **README_VULNERABLE.md** : Ce fichier
- **COMPARAISON.md** : Tableau comparatif détaillé

---

## ⚠️ SÉCURITÉ ET RESPONSABILITÉ

### 🚫 NE JAMAIS
- Utiliser ce code en production
- Déployer sur un serveur accessible publiquement
- Stocker des données réelles
- Utiliser comme base pour un vrai projet

### ✅ UTILISATION LÉGITIME
- Formation en sécurité
- Démonstrations pédagogiques
- Tests de pénétration dans un environnement contrôlé
- Comparaison avec code sécurisé

---

## 🎓 OBJECTIF PÉDAGOGIQUE

Cette version démontre que :

1. 👁️ **L'apparence ne garantit PAS la sécurité**
   - Deux sites identiques visuellement
   - Niveaux de sécurité complètement différents

2. 🔒 **La sécurité est dans le CODE**
   - Pas dans le design
   - Pas dans l'UX
   - Mais dans l'implémentation backend

3. 🛠️ **Les vulnérabilités communes sont dangereuses**
   - Injection SQL
   - Hachage faible
   - Secrets exposés
   - Path Traversal
   - XSS

4. 📊 **L'analyse de sécurité est ESSENTIELLE**
   - Ne jamais faire confiance à l'apparence
   - Analyser le code source
   - Tester les vulnérabilités

---

## 📝 CONCLUSION

Cette version **TrustArchive-Vulnerable** est l'exemple parfait pour montrer que :

> **"Un site peut avoir l'air ultra-professionnel et moderne tout en étant complètement vulnérable."**

C'est pourquoi l'analyse de sécurité avec des outils comme celui que vous présentez est **CRITIQUE** !

---

**Créé par** : MiniMax Agent 🤖  
**Version** : 2.0 Vulnerable avec Tailwind CSS  
**Date** : 2025-10-22  

**⚠️ À des fins éducatives UNIQUEMENT**
