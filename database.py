import sqlite3
from datetime import datetime

DATABASE = 'music_app.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with tables and seed data"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create user_profiles table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT,
            mood TEXT,
            face_image TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create music table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS music (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            artist TEXT,
            genre TEXT,
            mood TEXT NOT NULL,
            image_url TEXT,
            audio_url TEXT,
            release_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Check if music table is empty, if so seed it
    cursor.execute('SELECT COUNT(*) FROM music')
    count = cursor.fetchone()[0]
    
    if count == 0:
        # Seed initial music data with different moods
        music_data = [
            ('Relax Beats', 'Lo-fi Artist', 'Chill', 'Relax', 
             'https://picsum.photos/300/200?music=1', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3', '2024-01-01'),
            
            ('Morning Vibes', 'Pop Star', 'Pop', 'Happy', 
             'https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3', '2024-01-05'),
            
            ('Soft Melody', 'Instrumental Group', 'Instrumental', 'Relax', 
             'https://images.unsplash.com/photo-1507838153414-b4b713384a76', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3', '2024-01-10'),
            
            ('Focus Flow', 'Ambient Sounds', 'Ambient', 'Focus', 
             'https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3', '2024-01-15'),
            
            ('Party Hits', 'DJ Mix', 'Dance', 'Party', 
             'https://images.unsplash.com/photo-1505740420928-5e560c06d30e', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3', '2024-01-20'),
            
            ('Sleep Sounds', 'Nature Vibes', 'Calm', 'Sleep', 
             'https://images.unsplash.com/photo-1524678606370-a47ad25cb82a', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3', '2024-01-25'),
            
            ('Rock Energy', 'Rock Band', 'Rock', 'Energetic', 
             'https://images.unsplash.com/photo-1511379938547-c1f69419868d', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-7.mp3', '2024-02-01'),
            
            ('Jazz Nights', 'Jazz Ensemble', 'Jazz', 'Relax', 
             'https://images.unsplash.com/photo-1506157786151-b8491531f063', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3', '2024-02-05'),
            
            ('EDM Drop', 'Electronic Producer', 'EDM', 'Party', 
             'https://images.unsplash.com/photo-1514525253161-7a46d19cd819', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-9.mp3', '2024-02-10'),
            
            ('Classical Peace', 'Orchestra', 'Classical', 'Relax', 
             'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-10.mp3', '2024-02-15'),
            
            ('Workout Energy', 'Fitness Beats', 'EDM', 'Energetic', 
             'https://picsum.photos/300/200?music=3', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3', '2024-02-20'),
            
            ('Sad Piano', 'Emotional Artist', 'Piano', 'Sad', 
             'https://images.unsplash.com/photo-1520523839897-bd0b52f945a0', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3', '2024-03-01'),
            
            ('Happy Summer', 'Beach Vibes', 'Pop', 'Happy', 
             'https://images.unsplash.com/photo-1501612780327-45045538702b', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3', '2024-03-05'),
            
            ('Deep Focus', 'Study Music', 'Ambient', 'Focus', 
             'https://images.unsplash.com/photo-1519389950473-47ba0277781c', 
             'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3', '2024-03-10'),
        ]
        
        cursor.executemany('''
            INSERT INTO music (title, artist, genre, mood, image_url, audio_url, release_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', music_data)
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

# User operations
def create_user(username, email, password):
    """Create a new user"""
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO users (username, email, password)
            VALUES (?, ?, ?)
        ''', (username, email, password))
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    except sqlite3.IntegrityError:
        conn.close()
        return None

def get_user_by_username(username):
    """Get user by username"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def verify_user(username, password):
    """Verify user credentials"""
    user = get_user_by_username(username)
    if user and user['password'] == password:
        return user
    return None

# Profile operations
def save_user_profile(user_id, name, mood, face_image=None):
    """Save or update user profile"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if profile exists
    cursor.execute('SELECT id FROM user_profiles WHERE user_id = ?', (user_id,))
    existing = cursor.fetchone()
    
    if existing:
        cursor.execute('''
            UPDATE user_profiles 
            SET name = ?, mood = ?, face_image = ?, updated_at = CURRENT_TIMESTAMP
            WHERE user_id = ?
        ''', (name, mood, face_image, user_id))
    else:
        cursor.execute('''
            INSERT INTO user_profiles (user_id, name, mood, face_image)
            VALUES (?, ?, ?, ?)
        ''', (user_id, name, mood, face_image))
    
    conn.commit()
    conn.close()

def get_user_profile(user_id):
    """Get user profile"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM user_profiles WHERE user_id = ?', (user_id,))
    profile = cursor.fetchone()
    conn.close()
    return profile

# Music operations
def get_all_music():
    """Get all music"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM music ORDER BY created_at DESC')
    music = cursor.fetchall()
    conn.close()
    return music

def get_music_by_mood(mood):
    """Get music filtered by mood"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM music WHERE mood = ? ORDER BY created_at DESC', (mood,))
    music = cursor.fetchall()
    conn.close()
    return music

def add_music(title, artist, genre, mood, image_url, audio_url, release_date):
    """Add new music to database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO music (title, artist, genre, mood, image_url, audio_url, release_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (title, artist, genre, mood, image_url, audio_url, release_date))
    conn.commit()
    music_id = cursor.lastrowid
    conn.close()
    return music_id

def delete_music(music_id):
    """Delete a music entry by ID"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM music WHERE id = ?', (music_id,))
    conn.commit()
    conn.close()

def get_music_by_id(music_id):
    """Get a single music entry by ID"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM music WHERE id = ?', (music_id,))
    music = cursor.fetchone()
    conn.close()
    return music

def update_music(music_id, title, artist, genre, mood, image_url, release_date, new_audio_url=None):
    """Update an existing music entry. If new_audio_url is provided, replaces the audio."""
    conn = get_db()
    cursor = conn.cursor()
    if new_audio_url:
        cursor.execute('''
            UPDATE music
            SET title = ?, artist = ?, genre = ?, mood = ?, image_url = ?, audio_url = ?, release_date = ?
            WHERE id = ?
        ''', (title, artist, genre, mood, image_url, new_audio_url, release_date, music_id))
    else:
        cursor.execute('''
            UPDATE music
            SET title = ?, artist = ?, genre = ?, mood = ?, image_url = ?, release_date = ?
            WHERE id = ?
        ''', (title, artist, genre, mood, image_url, release_date, music_id))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
