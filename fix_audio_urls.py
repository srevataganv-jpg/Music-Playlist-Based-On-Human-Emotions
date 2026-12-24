"""
This script updates all music audio URLs in the database to use working CORS-friendly sources.
Run this script to fix audio playback issues.
"""

import sqlite3

DATABASE = 'music_app.db'

def fix_audio_urls():
    """Update all audio URLs to use SoundHelix URLs that work with CORS"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Get all music entries
    cursor.execute('SELECT id, title FROM music')
    music_list = cursor.fetchall()
    
    # SoundHelix has 10 free sample tracks that work great
    soundhelix_urls = [
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-7.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-9.mp3',
        'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-10.mp3',
    ]
    
    # Update each music entry with a working URL
    for i, (music_id, title) in enumerate(music_list):
        url = soundhelix_urls[i % len(soundhelix_urls)]  # Cycle through available URLs
        cursor.execute('UPDATE music SET audio_url = ? WHERE id = ?', (url, music_id))
        print(f"Updated '{title}' with audio URL: {url}")
    
    conn.commit()
    conn.close()
    print(f"\n✅ Successfully updated {len(music_list)} music entries!")
    print("All audio URLs now use CORS-friendly SoundHelix sources.")

if __name__ == '__main__':
    fix_audio_urls()
