# GenFeed - AI Short Video Creation & Social Platform

![GenFeed](https://img.shields.io/badge/GenFeed-v0.1.0-8B5CF6?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=for-the-badge&logo=fastapi)
![React Native](https://img.shields.io/badge/React_Native-0.73-61DAFB?style=for-the-badge&logo=react)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql)

A mobile-first application that enables users to generate, view, remix, and share AI-generated short videos using modern text-to-video APIs (Pika Labs, Runway ML).

## 🌟 Features

- **AI Video Generation**: Create videos from text prompts with multiple visual styles
- **Social Feed**: Browse and discover AI-generated videos (TikTok/Reels-style)
- **User Engagement**: Like, comment, and remix videos
- **User Profiles**: Track your creations and engagement stats
- **Content Moderation**: Built-in safety and content filtering
- **Multiple AI Providers**: Support for Pika Labs, Runway ML, and mock generation

## 🏗️ Architecture

```
Frontend (React Native/Expo)
   ↓
FastAPI Backend
   ↓
Redis Queue → AI Model API (Runway/Pika)
   ↓
AWS S3 Storage → CDN
   ↓
PostgreSQL Database
```

## 🚀 Quick Start

### Prerequisites

- **Backend**:
  - Python 3.9+
  - PostgreSQL 14+
  - Redis 6+

- **Frontend**:
  - Node.js 18+
  - npm or yarn
  - Expo CLI

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file from example:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Initialize database:
```bash
# Create PostgreSQL database
createdb genfeed

# Run migrations (creates tables)
python -m app.main
```

6. Start the server:
```bash
uvicorn app.main:app --reload
```

Server will be available at `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
# or
yarn install
```

3. Create `.env` file:
```bash
cp .env.example .env
# Edit with your API URL
```

4. Start Expo:
```bash
npm start
# or
expo start
```

5. Run on device:
- **iOS**: Press `i` or scan QR code with Camera app
- **Android**: Press `a` or scan QR code with Expo Go app
- **Web**: Press `w`

## 📁 Project Structure

### Backend (`/backend`)
```
backend/
├── app/
│   ├── api/              # API endpoints
│   │   ├── generate.py   # Video generation
│   │   ├── feed.py       # Feed & discovery
│   │   ├── user.py       # User management
│   │   └── social.py     # Likes, comments, remixes
│   ├── core/             # Core configuration
│   │   ├── config.py     # Settings management
│   │   ├── database.py   # Database setup
│   │   └── video_generator.py  # AI provider abstraction
│   ├── models/           # Database models
│   │   ├── user.py
│   │   ├── video.py
│   │   ├── like.py
│   │   └── comment.py
│   └── utils/            # Utilities
│       ├── s3.py         # AWS S3 operations
│       ├── redis.py      # Redis client
│       └── auth.py       # Authentication
└── tests/                # Test suite
```

### Frontend (`/frontend`)
```
frontend/
├── screens/              # Main screens
│   ├── GenerateScreen.js
│   ├── FeedScreen.js
│   ├── ProfileScreen.js
│   └── VideoPlayer.js
├── components/           # Reusable components
│   ├── VideoCard.js
│   ├── StylePicker.js
│   ├── Loader.js
│   └── PromptInput.js
├── hooks/                # Custom hooks
│   └── useGenerateVideo.js
└── services/             # API client
    └── api.js
```

## 🔧 Configuration

### Backend Environment Variables

Key configuration options in `.env`:

```env
# Video Generation Provider
VIDEO_GEN_PROVIDER=mock  # Options: mock, pika, runway

# Database
DATABASE_URL=postgresql://user:pass@localhost/genfeed

# AWS S3 (for video storage)
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
S3_BUCKET_NAME=genfeed-videos

# Authentication Provider
AUTH_PROVIDER=clerk  # Options: clerk, supabase
CLERK_SECRET_KEY=your_clerk_key

# Content Moderation
ENABLE_CONTENT_FILTERING=True
OPENAI_API_KEY=your_openai_key
```

### Frontend Environment Variables

```env
EXPO_PUBLIC_API_URL=http://localhost:8000
EXPO_PUBLIC_AUTH_PROVIDER=clerk
EXPO_PUBLIC_CLERK_PUBLISHABLE_KEY=your_key
```

## 🎨 API Endpoints

### Generation
- `POST /api/generate` - Generate a video from prompt
- `GET /api/generate/status/{job_id}` - Check generation status

### Feed
- `GET /api/feed` - Get paginated video feed
- `GET /api/feed/{video_id}` - Get single video
- `GET /api/feed/user/{username}` - Get user's videos

### User
- `GET /api/user/me` - Get current user
- `PUT /api/user/me` - Update profile
- `GET /api/user/{username}` - Get user profile
- `GET /api/user/{username}/stats` - Get user statistics

### Social
- `POST /api/like/{video_id}` - Like a video
- `DELETE /api/like/{video_id}` - Unlike a video
- `POST /api/comment/{video_id}` - Add comment
- `GET /api/comments/{video_id}` - Get comments
- `POST /api/remix/{video_id}` - Remix a video

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🔒 Security

- **Content Moderation**: Uses OpenAI Moderation API for prompt filtering
- **Authentication**: Supports Clerk and Supabase Auth
- **Rate Limiting**: API rate limiting per user
- **Input Validation**: Pydantic models for request validation
- **CORS**: Configurable CORS origins

## 🚧 Development Roadmap

- [x] Initial project setup
- [x] Backend API implementation
- [x] Frontend React Native app
- [x] Mock video generator
- [ ] Real AI provider integration (Pika Labs/Runway)
- [ ] User authentication (Clerk/Supabase)
- [ ] AWS S3 integration
- [ ] Redis queue for async generation
- [ ] Push notifications
- [ ] Video analytics dashboard
- [ ] Monetization features

## 📝 Development Notes

### Using Mock Generator

The project includes a mock video generator for development without API keys:

```python
# In .env
VIDEO_GEN_PROVIDER=mock
```

This returns mock video URLs and simulates generation delays.

### Adding Real AI Providers

1. **Pika Labs**:
   - Set `VIDEO_GEN_PROVIDER=pika`
   - Add `PIKA_API_KEY` to `.env`
   - Implement `PikaGenerator` class in `video_generator.py`

2. **Runway ML**:
   - Set `VIDEO_GEN_PROVIDER=runway`
   - Add `RUNWAY_API_KEY` to `.env`
   - Implement `RunwayGenerator` class in `video_generator.py`

## 📄 Documentation

- **Main README**: This file
- **Backend README**: `/backend/README.md`
- **Frontend README**: `/frontend/README.md`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check documentation in respective README files
- Review API documentation at `http://localhost:8000/docs`

---

Built with ❤️ using FastAPI, React Native, and AI
