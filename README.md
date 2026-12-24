# Flask Music Recommendation Application

A mood-based music recommendation web application built with Flask and SQLite.

## Features

- **User Authentication**: Register and login system
- **Admin Panel**: Manage music library (username: `admin`, password: `admin123`)
- **Mood-Based Recommendations**: Select your mood and get personalized music recommendations
- **Music Categories**: Happy, Sad, Relax, Energetic, Focus, Party, Sleep
- **Music Player**: Play music directly in the browser

## Project Structure

```
nikita project/
├── app.py                  # Main Flask application
├── database.py             # Database operations and models
├── requirements.txt        # Python dependencies
├── music_app.db           # SQLite database (created automatically)
├── templates/             # HTML templates
│   ├── admin.html         # Admin login page
│   ├── login.html         # User login/register page
│   ├── profile.html       # User profile with mood selection
│   ├── music.html         # Music recommendations page
│   └── admin_panel.html   # Admin panel for managing music
└── static/                # Static files
    └── images/
        └── background.png
```

## Installation

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize the database** (if not already done):
   ```bash
   python database.py
   ```

## Running the Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### For Users:

1. **Register**: Create a new account at the login page
2. **Login**: Use your credentials to log in
3. **Set Profile**: 
   - Enter your name
   - Select your current mood (Happy, Sad, Relax, etc.)
   - Optionally allow camera access for profile picture
4. **View Recommendations**: See music filtered by your selected mood
5. **Play Music**: Click play buttons to listen to music

### For Admins:

1. **Admin Login**: Navigate to `/admin` or use the admin login page
   - Username: `admin`
   - Password: `admin123`
2. **Manage Music**: 
   - View all music in the library
   - Add new music with mood categories
   - Assign mood tags to music for recommendations

## Mood Categories

The application supports the following mood categories:
- 😊 **Happy**: Upbeat, cheerful music
- 😢 **Sad**: Emotional, melancholic music
- 😌 **Relax**: Calm, soothing music
- ⚡ **Energetic**: High-energy, motivating music
- 🎯 **Focus**: Concentration and study music
- 🎉 **Party**: Dance and club music
- 😴 **Sleep**: Peaceful music for relaxation

## Database Schema

- **users**: User accounts (id, username, email, password)
- **user_profiles**: User preferences (user_id, name, mood, face_image)
- **music**: Music library (id, title, artist, genre, mood, image_url, audio_url, release_date)

## API Endpoints

- `GET /` - Home page (redirects to login)
- `GET/POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout
- `GET/POST /profile` - User profile and mood selection
- `GET /music` - Music recommendations based on mood
- `GET/POST /admin` - Admin login
- `GET/POST /admin/panel` - Admin music management
- `GET /admin/logout` - Admin logout
- `GET /api/music/<mood>` - API to get music by mood (JSON)

## Default Music

The database comes pre-seeded with 14 music tracks across different moods including:
- Relax Beats (Relax)
- Morning Vibes (Happy)
- Focus Flow (Focus)
- Party Hits (Party)
- Rock Energy (Energetic)
- Sleep Sounds (Sleep)
- Sad Piano (Sad)
- And more...

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with glassmorphism effects
- **Audio**: HTML5 Audio API

## Notes

- The application uses Flask sessions for user authentication
- Camera access in profile is optional and only used for profile pictures
- Music audio URLs point to free SoundHelix samples for demonstration
- In production, use proper password hashing (e.g., bcrypt, werkzeug.security)
- Change the Flask secret key before deploying to production

## Future Enhancements

- Password hashing for security
- File upload for custom music
- Playlist creation
- Music rating system
- Social sharing features
- Advanced recommendation algorithms
