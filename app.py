from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import database as db
import os
import uuid
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {'mp3', 'wav', 'ogg', 'flac'}
# Use absolute path so files are always saved in the right place
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'  # Change this in production
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize database on first run
if not os.path.exists('music_app.db'):
    db.init_db()

# Routes
@app.route('/')
def index():
    """Landing page - redirect to login"""
    if 'user_id' in session:
        return redirect(url_for('music'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if not username or not password:
            flash('Please enter username and password', 'error')
            return render_template('login.html')
        
        user = db.verify_user(username, password)
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('Login successful!', 'success')
            return redirect(url_for('music'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    """User registration"""
    username = request.form.get('username', '').strip()
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '').strip()
    
    if not username or not email or not password:
        flash('Please fill all fields', 'error')
        return redirect(url_for('login'))
    
    if '@' not in email:
        flash('Please enter a valid email address', 'error')
        return redirect(url_for('login'))
    
    user_id = db.create_user(username, email, password)
    if user_id:
        flash('Registration successful! Please login.', 'success')
    else:
        flash('Username already exists. Please choose another one.', 'error')
    
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('login'))

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    """User profile page with mood selection"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        mood = request.form.get('mood', '').strip()
        face_image = request.form.get('faceImage', '')
        
        if name and mood:
            db.save_user_profile(session['user_id'], name, mood, face_image)
            session['user_mood'] = mood
            flash(f'Profile saved for {name}! 🎧 Generating playlist...', 'success')
            return redirect(url_for('music'))
        else:
            flash('Please fill all fields', 'error')
    
    # Get existing profile if any
    profile = db.get_user_profile(session['user_id'])
    return render_template('profile.html', profile=profile)

@app.route('/music')
def music():
    """Music recommendations page based on user mood"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Get user profile to check mood
    profile = db.get_user_profile(session['user_id'])
    
    if profile and profile['mood']:
        # Get music filtered by mood
        music_list = db.get_music_by_mood(profile['mood'])
        user_mood = profile['mood']
    else:
        # No mood set, show all music
        music_list = db.get_all_music()
        user_mood = None
    
    return render_template('music.html', music_list=music_list, user_mood=user_mood, username=session.get('username'))

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        # Static admin credentials
        if username == 'admin' and password == 'admin123':
            session['is_admin'] = True
            session['admin_user'] = username
            flash('Admin login successful!', 'success')
            return redirect(url_for('admin_panel'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('admin.html')

@app.route('/admin/panel', methods=['GET', 'POST'])
def admin_panel():
    """Admin panel for managing music"""
    if 'is_admin' not in session:
        return redirect(url_for('admin_login'))
    
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        artist = request.form.get('artist', 'Unknown Artist').strip()
        genre = request.form.get('genre', '').strip()
        mood = request.form.get('mood', '').strip()
        image_url = request.form.get('image_url', 'https://picsum.photos/300/200').strip()
        release_date = request.form.get('release_date', '')

        audio_file = request.files.get('audio_file')
        audio_url = ''

        if audio_file and audio_file.filename:
            if not allowed_file(audio_file.filename):
                flash('Invalid file type. Allowed: MP3, WAV, OGG, FLAC', 'error')
                music_list = db.get_all_music()
                return render_template('admin_panel.html', music_list=music_list)

            # Get extension from original filename
            ext = audio_file.filename.rsplit('.', 1)[-1].lower()
            # secure_filename may return '' for non-ASCII names — fallback to UUID
            safe_name = secure_filename(audio_file.filename)
            if not safe_name:
                safe_name = uuid.uuid4().hex + '.' + ext

            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)
            audio_file.save(save_path)
            audio_url = '/static/uploads/' + safe_name
            print(f'[UPLOAD] Saved: {save_path}  URL: {audio_url}')

        if title and mood and audio_url:
            db.add_music(title, artist, genre, mood, image_url, audio_url, release_date)
            flash('Music added successfully! 🎵', 'success')
            print(f'[DB] Added music: {title} | mood={mood} | url={audio_url}')
        else:
            flash('Please fill in all required fields (title, mood, and audio file)', 'error')
            print(f'[WARN] Missing fields — title={title!r} mood={mood!r} audio_url={audio_url!r}')
    
    # Get all music
    music_list = db.get_all_music()
    return render_template('admin_panel.html', music_list=music_list)

@app.route('/admin/delete/<int:music_id>', methods=['POST'])
def admin_delete_music(music_id):
    """Delete a music entry"""
    if 'is_admin' not in session:
        return redirect(url_for('admin_login'))
    db.delete_music(music_id)
    flash('Music deleted successfully! 🗑️', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/edit/<int:music_id>', methods=['POST'])
def admin_edit_music(music_id):
    """Edit/update a music entry"""
    if 'is_admin' not in session:
        return redirect(url_for('admin_login'))
    title = request.form.get('title', '').strip()
    artist = request.form.get('artist', 'Unknown Artist').strip()
    genre = request.form.get('genre', '').strip()
    mood = request.form.get('mood', '').strip()
    image_url = request.form.get('image_url', '').strip()
    release_date = request.form.get('release_date', '')

    if not title or not mood:
        flash('Title and mood are required fields.', 'error')
        return redirect(url_for('admin_panel'))

    # Handle optional audio file replacement
    audio_file = request.files.get('audio_file')
    new_audio_url = None
    if audio_file and audio_file.filename:
        if not allowed_file(audio_file.filename):
            flash('Invalid file type. Allowed: MP3, WAV, OGG, FLAC', 'error')
            return redirect(url_for('admin_panel'))
        ext = audio_file.filename.rsplit('.', 1)[-1].lower()
        safe_name = secure_filename(audio_file.filename)
        if not safe_name:
            safe_name = uuid.uuid4().hex + '.' + ext
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)
        audio_file.save(save_path)
        new_audio_url = '/static/uploads/' + safe_name

    db.update_music(music_id, title, artist, genre, mood, image_url, release_date, new_audio_url)
    flash('Music updated successfully! ✏️', 'success')
    return redirect(url_for('admin_panel'))


@app.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    session.pop('is_admin', None)
    session.pop('admin_user', None)
    flash('Admin logged out successfully!', 'success')
    return redirect(url_for('admin_login'))

@app.route('/api/music/<mood>')
def api_music_by_mood(mood):
    """API endpoint to get music by mood"""
    music_list = db.get_music_by_mood(mood)
    return jsonify([dict(m) for m in music_list])

if __name__ == '__main__':
    # Initialize database if not exists
    if not os.path.exists('music_app.db'):
        db.init_db()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
