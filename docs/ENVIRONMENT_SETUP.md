# Environment Setup & Dependencies Guide

## System Requirements

### Operating System
- Windows 10+ / macOS 10.14+ / Linux (Ubuntu 20.04+)

### Software Prerequisites
- **Python**: 3.10 or higher
- **Node.js**: 16.0.0 or higher
- **npm**: 8.0.0 or higher (comes with Node.js)
- **Git**: 2.25 or higher
- **PostgreSQL**: 13+ (for production) OR SQLite (for development)

---

## Python Backend Dependencies

### Core Framework & Server
```
fastapi==0.104.1              # Web framework (async support)
uvicorn[standard]==0.24.0     # ASGI server with uvloop & httptools
pydantic==2.4.2               # Data validation using Python type hints
pydantic-settings==2.0.3      # Environment variable management
```

**Purpose**: FastAPI provides modern async web framework with automatic API documentation (Swagger/OpenAPI). Uvicorn is production-ready ASGI server.

### Google Gemini API Integration
```
google-generativeai==0.3.0    # Google's generative AI API client
```

**Purpose**: Access to Gemini 1.5 Flash for LLM-powered emotion analysis, context extraction, and coping strategy generation.

### Audio Processing & Feature Extraction
```
librosa==0.10.0               # Audio analysis library (ML audio toolkit)
soundfile==0.12.1             # Read/write audio files
numpy==1.24.3                 # Numerical computing (required by librosa)
scipy==1.11.4                 # Scientific computing (signal processing)
```

**Purpose**: 
- `librosa`: Extracts spectral features, pitch, energy, MFCC (Mel-frequency cepstral coefficients)
- `soundfile`: Handles WAV/MP3 file I/O
- `numpy/scipy`: Foundation for signal processing and feature vectors

**Audio Features Extracted**:
- Pitch (mean, variance, stability)
- Energy (RMS, spectral centroid, decline rate)
- Temporal features (speech rate, pause duration)
- Spectral entropy (vocal quality indicators)

### File Upload & Multipart Handling
```
python-multipart==0.0.6       # Parse multipart/form-data
python-magic-bin==0.4.14      # File type detection
```

**Purpose**: Handle audio file uploads in multipart POST requests. Validation of file types.

### Database & ORM
```
sqlalchemy==2.0.23            # SQL toolkit & ORM
psycopg2-binary==2.9.9        # PostgreSQL adapter
alembic==1.12.1               # Database migration tool
```

**Purpose**:
- SQLAlchemy: Define data models, query builder, supports multiple databases
- psycopg2: PostgreSQL driver for production deployments
- Alembic: Version control for database schema changes

**Database Models**:
- Users (profile, preferences, authentication)
- Sessions (analysis records, timestamps)
- EmotionalHistory (tracked emotions over time)
- CopingExercises (user engagement with interventions)

### Authentication & Security
```
pyjwt==2.8.1                  # JWT token generation & verification
passlib[bcrypt]==1.7.4        # Password hashing (bcrypt)
python-jose[cryptography]==3.3.0  # JWT with cryptography backend
cryptography==41.0.7          # Encryption library
```

**Purpose**:
- JWT: Stateless authentication for API requests
- passlib: Securely hash user passwords (bcrypt with salt)
- cryptography: Encrypt sensitive data at rest

### Configuration & Environment
```
python-dotenv==1.0.0          # Load .env files into environment variables
```

**Purpose**: Manage API keys, database URLs, secrets without hardcoding in source code.

### Data Processing
```
email-validator==2.1.0        # Validate email addresses
```

### Async & Background Tasks
```
celery==5.3.4                 # Distributed task queue
redis==5.0.1                  # Cache & message broker for Celery
```

**Purpose**: Offload long-running tasks (audio processing, LLM calls) to background workers without blocking API.

### CORS & Middleware
```
fastapi-cors==0.0.6           # CORS support for cross-origin requests from frontend
```

### Logging & Monitoring
```
python-logging-loki==0.3.2    # Send logs to Grafana Loki
sentry-sdk==1.38.0            # Error tracking & exception monitoring
```

### Testing
```
pytest==7.4.3                 # Testing framework
pytest-asyncio==0.21.1        # Async test support
httpx==0.25.2                 # Async HTTP client for testing
```

### Code Quality Tools
```
black==23.12.0                # Code formatter
flake8==6.1.0                 # Style guide enforcement
isort==5.13.2                 # Import statement organizer
mypy==1.7.1                   # Static type checker
```

### Development Tools
```
ipython==8.18.1               # Enhanced Python shell
jupyter==1.0.0                # Jupyter notebooks for exploration
```

---

## Frontend (React) Dependencies

### Core Framework
```
react@18.2.0                  # JavaScript UI library
react-dom@18.2.0              # React bindings for DOM
react-router-dom@6.20.0       # Client-side routing
```

**Purpose**: React is the UI framework; react-router enables multi-page navigation.

### Styling & UI
```
tailwindcss@3.3.6             # Utility-first CSS framework
postcss@8.4.32                # CSS transformations
autoprefixer@10.4.16          # Add vendor prefixes for cross-browser support
```

**Purpose**: Tailwind provides pre-built utility classes for rapid responsive design (mobile-first).

### API Communication
```
axios@1.6.2                   # HTTP client (simpler than fetch API)
```

**Purpose**: Make REST API calls to backend `/api/analyze` endpoint with interceptors for auth tokens.

### Data Visualization
```
recharts@2.10.3               # React charting library
```

**Purpose**: Dashboard charts displaying emotional trends, burnout risk over time, vocal biomarker evolution.

### Icons
```
react-icons@4.12.0            # SVG icon library (FontAwesome, Feather, etc.)
```

### Form Management
```
react-hook-form@7.48.0        # Form state & validation
```

**Purpose**: Handle audio recorder form, text input, file uploads with client-side validation.

### Utilities
```
clsx@2.0.0                    # Utility for conditional CSS classes
classnames@2.3.2              # Similar to clsx
```

### Build Tools (Dev Dependencies)
```
@vitejs/plugin-react          # Vite plugin for React fast refresh
vite@5.0.0                    # Next-generation build tool (faster than webpack)
```

**Purpose**: Vite provides extremely fast dev server with hot module replacement (HMR).

### Development & Code Quality
```
eslint@8.55.0                 # JavaScript linter
eslint-plugin-react@7.33.2    # React-specific linting rules
prettier@3.1.1                # Code formatter
```

---

## Installation Steps

### Step 1: Clone Repository & Navigate
```bash
git clone https://github.com/yourusername/ai-for-mental-health-support.git
cd ai-for-mental-health-support
```

### Step 2: Backend Setup

#### Option A: Using venv (Recommended for Windows)
```powershell
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
# Then edit .env with your Google API key and database URL
```

#### Option B: Using conda
```bash
conda create -n mental_health python=3.10
conda activate mental_health
pip install -r requirements.txt
```

### Step 3: Frontend Setup
```bash
cd ../frontend

# Install Node dependencies
npm install

# Create environment file
copy .env.example .env.local
# Edit .env.local with your API endpoint
```

### Step 4: Database Setup (PostgreSQL)
```bash
# Create database
createdb mental_health_db

# Run migrations (when available)
cd ../backend
alembic upgrade head
```

### Step 5: Start Development Servers

#### Terminal 1: Backend
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Backend runs on `http://localhost:8000`  
API docs: `http://localhost:8000/docs` (Swagger UI)

#### Terminal 2: Frontend
```bash
cd frontend
npm run dev
```
Frontend runs on `http://localhost:5173` (Vite default)

---

## Google Gemini API Setup

1. **Get API Key**:
   - Visit [ai.google.dev](https://ai.google.dev)
   - Sign in with Google account
   - Create new API project
   - Generate API key

2. **Add to Backend .env**:
   ```
   GOOGLE_API_KEY=AIzaUe8aBc1234567890_xyz...
   ```

3. **Install Package** (already in requirements.txt):
   ```
   google-generativeai==0.3.0
   ```

4. **Example Usage in Backend**:
   ```python
   import google.generativeai as genai
   
   genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
   model = genai.GenerativeModel("gemini-1.5-flash")
   response = model.generate_content(f"Analyze emotion: {user_text}")
   ```

---

## Dependency Size Reference

| Component | Size |
|-----------|------|
| Python venv | ~500MB |
| node_modules (frontend) | ~800MB |
| Total after install | ~1.3GB |

---

## Python Version Compatibility

- **Minimum**: Python 3.10 (type hints, async/await)
- **Recommended**: Python 3.11+
- **Tested**: 3.10, 3.11, 3.12

**Check your version**:
```bash
python --version
```

---

## Troubleshooting

### ImportError: No module named 'librosa'
```bash
# Ensure virtual environment is activated
pip install librosa --upgrade
```

### CORS Error from Frontend
- Ensure backend `.env` has correct `FRONTEND_URL`
- Check `fastapi-cors` is installed
- Backend must allow frontend origin in CORS middleware

### Google API Key Invalid
- Verify key in `.env` file
- Check if API quota exceeded (free tier: 60 requests/minute)
- Regenerate key in Google Cloud Console

### Database Connection Error
- Verify PostgreSQL is running: `psql -U postgres`
- Check `DATABASE_URL` in `.env` matches actual database
- For SQLite: use `sqlite:///./test.db` format

---

## Optional: Development with Docker

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mental_health_db
    ports:
      - "5432:5432"
  
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
```

Run:
```bash
docker-compose up -d
```

---

## Next Steps

1. ✅ Install all dependencies above
2. ✅ Create `.env` files with credentials
3. ✅ Start backend & frontend servers
4. ✅ Test `/api/analyze` endpoint
5. 📖 Read [docs/API_SPECIFICATION.md](../docs/API_SPECIFICATION.md)
6. 💻 Begin implementation in `backend/app/routes/analyze.py`

---

**Last Updated**: March 2024
