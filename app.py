from flask import Flask, render_template, request, redirect, url_for, session, flash, send_from_directory, jsonify
import sqlite3
import os
import hashlib
import secrets
from werkzeug.utils import secure_filename
from datetime import datetime
import uuid
import json

# Configuration avec secrets exposés (vulnérabilité intentionnelle)
app = Flask(__name__)
app.secret_key = 'super_secret_key_123_hardcoded'  # Vulnérabilité: secret hardcodé
API_TOKEN = 'sk-1234567890abcdef'  # Vulnérabilité: token API exposé
DATABASE_PASSWORD = 'admin123'  # Vulnérabilité: mot de passe hardcodé

# Configuration upload
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def init_db():
    """Initialise la base de données SQLite"""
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
    
    conn.commit()
    conn.close()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Vulnérabilité: Hachage faible (MD5)
        password_hash = hashlib.md5(password.encode()).hexdigest()
        
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        
        try:
            # Vulnérabilité: Injection SQL possible
            query = f"INSERT INTO users (username, email, password) VALUES ('{username}', '{email}', '{password_hash}')"
            cursor.execute(query)
            conn.commit()
            flash('Inscription réussie ! Vous pouvez maintenant vous connecter.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Ce nom d\'utilisateur ou email existe déjà.', 'error')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Vulnérabilité: Hachage MD5
        password_hash = hashlib.md5(password.encode()).hexdigest()
        
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        
        # Vulnérabilité: Injection SQL
        query = f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{password_hash}'"
        cursor.execute(query)
        user = cursor.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect(url_for('dashboard'))
        else:
            flash('Nom d\'utilisateur ou mot de passe incorrect.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    folder_id = request.args.get('folder_id', None)
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Récupérer les dossiers
    if folder_id:
        cursor.execute('SELECT * FROM folders WHERE user_id = ? AND parent_id = ?', (user_id, folder_id))
    else:
        cursor.execute('SELECT * FROM folders WHERE user_id = ? AND parent_id IS NULL', (user_id,))
    folders = cursor.fetchall()
    
    # Récupérer les fichiers
    if folder_id:
        cursor.execute('SELECT * FROM files WHERE user_id = ? AND folder_id = ?', (user_id, folder_id))
    else:
        cursor.execute('SELECT * FROM files WHERE user_id = ? AND folder_id IS NULL', (user_id,))
    files = cursor.fetchall()
    
    # Récupérer les notes
    if folder_id:
        cursor.execute('SELECT * FROM notes WHERE user_id = ? AND folder_id = ?', (user_id, folder_id))
    else:
        cursor.execute('SELECT * FROM notes WHERE user_id = ? AND folder_id IS NULL', (user_id,))
    notes = cursor.fetchall()
    
    # Récupérer toutes les étiquettes de l'utilisateur
    cursor.execute('SELECT * FROM labels WHERE user_id = ?', (user_id,))
    user_labels = cursor.fetchall()
    
    # Récupérer les étiquettes des dossiers
    folder_labels = {}
    for folder in folders:
        cursor.execute('''
            SELECT l.* FROM labels l 
            JOIN folder_labels fl ON l.id = fl.label_id 
            WHERE fl.folder_id = ?
        ''', (folder[0],))
        folder_labels[folder[0]] = cursor.fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', 
                         folders=folders, 
                         files=files, 
                         notes=notes,
                         user_labels=user_labels,
                         folder_labels=folder_labels,
                         current_folder=folder_id)

@app.route('/create_folder', methods=['POST'])
def create_folder():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    folder_name = request.form['folder_name']
    parent_id = request.form.get('parent_id', None)
    
    # Vulnérabilité: Pas de validation d'input - XSS possible
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL
    query = f"INSERT INTO folders (user_id, name, parent_id) VALUES ({user_id}, '{folder_name}', {parent_id if parent_id else 'NULL'})"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    return redirect(url_for('dashboard', folder_id=parent_id))

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if 'file' not in request.files:
        flash('Aucun fichier sélectionné', 'error')
        return redirect(url_for('dashboard'))
    
    file = request.files['file']
    folder_id = request.form.get('folder_id', None)
    
    if file.filename == '':
        flash('Aucun fichier sélectionné', 'error')
        return redirect(url_for('dashboard'))
    
    # Vulnérabilité: Path Traversal - pas de validation sécurisée du nom de fichier
    if file:
        filename = file.filename  # Pas d'utilisation de secure_filename!
        unique_filename = str(uuid.uuid4()) + '_' + filename
        
        # Vulnérabilité: Path Traversal possible
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(file_path)
        
        user_id = session['user_id']
        file_size = os.path.getsize(file_path)
        
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        
        # Vulnérabilité: Injection SQL
        query = f"INSERT INTO files (user_id, filename, original_name, file_path, file_size, folder_id) VALUES ({user_id}, '{unique_filename}', '{filename}', '{file_path}', {file_size}, {folder_id if folder_id else 'NULL'})"
        cursor.execute(query)
        conn.commit()
        conn.close()
        
        flash('Fichier uploadé avec succès!', 'success')
    
    return redirect(url_for('dashboard', folder_id=folder_id))

@app.route('/download/<filename>')
def download_file(filename):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Vulnérabilité: Path Traversal - pas de validation
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/search')
def search():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    query = request.args.get('q', '')
    user_id = session['user_id']
    
    if query:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        
        # Vulnérabilité: Injection SQL
        search_query = f"SELECT * FROM files WHERE user_id = {user_id} AND original_name LIKE '%{query}%'"
        cursor.execute(search_query)
        files = cursor.fetchall()
        conn.close()
        
        return jsonify({'files': files})
    
    return jsonify({'files': []})

# =====================================
# NOUVELLES FONCTIONNALITÉS
# =====================================

# 1. FONCTION DE SUPPRESSION (avec vulnérabilité injection SQL)
@app.route('/delete_file/<int:file_id>', methods=['POST'])
def delete_file(file_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL - pas de vérification de propriétaire
    query = f"SELECT file_path FROM files WHERE id = {file_id}"
    cursor.execute(query)
    file_info = cursor.fetchone()
    
    if file_info:
        file_path = file_info[0]
        # Suppression physique du fichier
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except:
            pass
        
        # Vulnérabilité: Injection SQL dans la suppression
        delete_query = f"DELETE FROM files WHERE id = {file_id}"
        cursor.execute(delete_query)
        conn.commit()
        flash('Fichier supprimé avec succès!', 'success')
    else:
        flash('Fichier non trouvé.', 'error')
    
    conn.close()
    return redirect(url_for('dashboard'))

@app.route('/delete_folder/<int:folder_id>', methods=['POST'])
def delete_folder(folder_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL - pas de vérification de propriétaire  
    # Vulnérabilité: IDOR - possible suppression de dossiers d'autres utilisateurs
    query = f"DELETE FROM folders WHERE id = {folder_id}"
    cursor.execute(query)
    
    # Supprimer aussi les fichiers dans le dossier
    files_query = f"DELETE FROM files WHERE folder_id = {folder_id}"
    cursor.execute(files_query)
    
    # Supprimer les notes du dossier
    notes_query = f"DELETE FROM notes WHERE folder_id = {folder_id}"
    cursor.execute(notes_query)
    
    # Supprimer les étiquettes du dossier
    labels_query = f"DELETE FROM folder_labels WHERE folder_id = {folder_id}"
    cursor.execute(labels_query)
    
    conn.commit()
    conn.close()
    
    flash('Dossier supprimé avec succès!', 'success')
    return redirect(url_for('dashboard'))

# 2. SYSTÈME DE NOTES TEXTE (avec vulnérabilité XSS)
@app.route('/create_note', methods=['POST'])
def create_note():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    title = request.form['note_title']
    content = request.form['note_content']
    folder_id = request.form.get('folder_id', None)
    
    # Vulnérabilité: XSS - pas d'échappement des données utilisateur
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL
    query = f"INSERT INTO notes (title, content, folder_id, user_id) VALUES ('{title}', '{content}', {folder_id if folder_id else 'NULL'}, {user_id})"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    flash('Note créée avec succès!', 'success')
    return redirect(url_for('dashboard', folder_id=folder_id))

@app.route('/edit_note/<int:note_id>', methods=['POST'])
def edit_note(note_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    title = request.form['note_title']
    content = request.form['note_content']
    
    # Vulnérabilité: XSS + Injection SQL
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    query = f"UPDATE notes SET title = '{title}', content = '{content}' WHERE id = {note_id}"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    flash('Note modifiée avec succès!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/delete_note/<int:note_id>', methods=['POST'])
def delete_note(note_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Vulnérabilité: IDOR + Injection SQL
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    query = f"DELETE FROM notes WHERE id = {note_id}"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    flash('Note supprimée avec succès!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/get_notes/<int:folder_id>')
def get_notes(folder_id):
    if 'user_id' not in session:
        return jsonify({'notes': []})
    
    user_id = session['user_id']
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Récupérer les notes du dossier
    if folder_id:
        cursor.execute('SELECT * FROM notes WHERE user_id = ? AND folder_id = ?', (user_id, folder_id))
    else:
        cursor.execute('SELECT * FROM notes WHERE user_id = ? AND folder_id IS NULL', (user_id,))
    
    notes = cursor.fetchall()
    conn.close()
    
    return jsonify({'notes': notes})

# 3. SYSTÈME D'ÉTIQUETTES POUR DOSSIERS (avec validation insuffisante)
@app.route('/create_label', methods=['POST'])
def create_label():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    name = request.form['label_name']
    color = request.form['label_color']
    
    # Vulnérabilité: Validation insuffisante des couleurs et noms
    # Pas de validation si la couleur est un code hex valide
    # Pas de limite sur la longueur du nom
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL
    query = f"INSERT INTO labels (name, color, user_id) VALUES ('{name}', '{color}', {user_id})"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    flash('Étiquette créée avec succès!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/add_label_to_folder', methods=['POST'])
def add_label_to_folder():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    folder_id = request.form['folder_id']
    label_id = request.form['label_id']
    
    # Vulnérabilité: Pas de vérification de propriété des dossiers/étiquettes
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL
    query = f"INSERT OR IGNORE INTO folder_labels (folder_id, label_id) VALUES ({folder_id}, {label_id})"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    flash('Étiquette ajoutée au dossier!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/remove_label_from_folder', methods=['POST'])
def remove_label_from_folder():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    folder_id = request.form['folder_id']
    label_id = request.form['label_id']
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnérabilité: Injection SQL
    query = f"DELETE FROM folder_labels WHERE folder_id = {folder_id} AND label_id = {label_id}"
    cursor.execute(query)
    conn.commit()
    conn.close()
    
    flash('Étiquette retirée du dossier!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/get_labels')
def get_labels():
    if 'user_id' not in session:
        return jsonify({'labels': []})
    
    user_id = session['user_id']
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM labels WHERE user_id = ?', (user_id,))
    labels = cursor.fetchall()
    conn.close()
    
    return jsonify({'labels': labels})

@app.route('/vulnerabilities')
def vulnerabilities():
    return render_template('vulnerabilities.html')

if __name__ == '__main__':
    init_db()
    # Vulnérabilité: Debug mode activé en production
    app.run(debug=True, host='0.0.0.0', port=5000)