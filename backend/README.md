# GenFeed Backend

FastAPI backend for the GenFeed AI video generation platform.

## 📋 Overview

This backend provides REST APIs for:
- AI video generation using Pika Labs, Runway ML, or mock providers
- User authentication and profile management
- Social features (likes, comments, remixes)
- Video feed and discovery
- Content moderation and safety

## 🚀 Quick Start

### Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Initialize database:
```bash
# Create PostgreSQL database
createdb genfeed

# Tables will be created automatically on first run
```

5. Run server:
```bash
uvicorn app.main:app --reload
```

Server runs at `http://localhost:8000`

## 📚 API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🏗️ Architecture

### Core Modules

#### 1. Video Generation (`/api/generate`)
```python
POST /api/generate
{
  "prompt": "A cat riding a skateboard",
  "style": "realistic"
}
```

Flow:
1. Validate prompt and check content moderation
2. Call AI provider (Pika/Runway/Mock)
3. Upload generated video to S3
4. Store metadata in PostgreSQL
5. Return video URL and job ID

#### 2. Feed (`/api/feed`)
```python
GET /api/feed?page=1&limit=20&sort_by=recent
```

Supports:
- Pagination
- Sorting (recent, trending, popular)
- User-specific feeds

#### 3. User Management (`/api/user`)
```python
GET /api/user/me
PUT /api/user/me
GET /api/user/{username}
GET /api/user/{username}/stats
```

#### 4. Social Interactions (`/api/*`)
```python
POST /api/like/{video_id}
DELETE /api/like/{video_id}
POST /api/comment/{video_id}
POST /api/remix/{video_id}
```

## 🔧 Configuration

### Environment Variables

```env
# App
DEBUG=True
APP_NAME=GenFeed

# Database
DATABASE_URL=postgresql://user:pass@localhost/genfeed

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# AWS S3
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
S3_BUCKET_NAME=genfeed-videos

# Video Provider
VIDEO_GEN_PROVIDER=mock  # mock, pika, runway
PIKA_API_KEY=your_pika_key
RUNWAY_API_KEY=your_runway_key

# Auth
AUTH_PROVIDER=clerk  # clerk, supabase
CLERK_SECRET_KEY=your_clerk_key
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key

# Moderation
OPENAI_API_KEY=your_openai_key
ENABLE_CONTENT_FILTERING=True
```

## 🗄️ Database Models

### User
- Authentication and profile data
- Stats (followers, videos, etc.)
- Relationships to videos, likes, comments

### Video
- Generated video metadata
- Prompt, style, provider info
- Engagement stats (views, likes, comments)
- Moderation flags

### Like
- User-video like relationships
- Unique constraint per user-video pair

### Comment
- Video comments
- Threading support (parent_id)
- Timestamps

## 🎯 Video Generator Abstraction

```python
class VideoGenerator(ABC):
    @abstractmethod
    def generate(self, prompt: str, style: str) -> Dict:
        pass

    @abstractmethod
    def check_status(self, job_id: str) -> Dict:
        pass
```

Implementations:
- `MockVideoGenerator` - For development/testing
- `PikaGenerator` - Pika Labs integration (TODO)
- `RunwayGenerator` - Runway ML integration (TODO)

## 🧪 Testing

Run tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app tests/
```

## 🔒 Security Features

1. **Authentication**: JWT-based auth via Clerk/Supabase
2. **Content Moderation**: OpenAI Moderation API
3. **Rate Limiting**: Per-user API limits
4. **Input Validation**: Pydantic models
5. **SQL Injection Protection**: SQLAlchemy ORM
6. **CORS**: Configurable origins

## 📊 Database Migrations

Using Alembic:

```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## 🚀 Deployment

### Using Docker

```bash
docker build -t genfeed-backend .
docker run -p 8000:8000 --env-file .env genfeed-backend
```

### Using Render/Railway

1. Connect repository
2. Set environment variables
3. Deploy with: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

## 📈 Performance Tips

1. **Database**:
   - Add indexes on frequently queried columns
   - Use connection pooling
   - Consider read replicas for scaling

2. **Caching**:
   - Redis for session data and job queues
   - Cache popular video metadata

3. **S3**:
   - Use CloudFront CDN for video delivery
   - Enable S3 Transfer Acceleration

4. **Background Jobs**:
   - Use Celery for async video generation
   - Process jobs in worker processes

## 🐛 Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL is running
pg_isready

# Test connection
psql -U username -d genfeed
```

### Redis Connection Issues
```bash
# Check Redis is running
redis-cli ping
```

### Import Errors
```bash
# Ensure in backend directory
cd backend

# Install in development mode
pip install -e .
```

## 📝 API Examples

### Generate Video
```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "A sunset over mountains", "style": "cinematic"}'
```

### Get Feed
```bash
curl http://localhost:8000/api/feed?page=1&limit=20&sort_by=trending
```

### Like Video
```bash
curl -X POST http://localhost:8000/api/like/123 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 🔄 Development Workflow

1. Create feature branch
2. Write code and tests
3. Run tests: `pytest`
4. Format code: `black app/`
5. Check linting: `flake8 app/`
6. Commit and push
7. Create pull request

## 📞 Support

- Check API docs at `/docs`
- Review test examples in `/tests`
- Open issues on GitHub

---

Built with FastAPI, PostgreSQL, and Redis
