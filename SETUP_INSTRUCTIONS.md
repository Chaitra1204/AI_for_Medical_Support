# Project Setup Instructions

## Directory Structure Creation

Run the following commands from the project root to create the full project structure:

### Using PowerShell (Windows)
```powershell
# Navigate to project root
cd "c:\Users\kiran\OneDrive\Desktop\Hackothan_Project"

# Create main directories
New-Item -ItemType Directory -Path "backend\app" -Force
New-Item -ItemType Directory -Path "backend\app\routes" -Force
New-Item -ItemType Directory -Path "backend\app\schemas" -Force
New-Item -ItemType Directory -Path "backend\app\services" -Force
New-Item -ItemType Directory -Path "backend\app\utils" -Force
New-Item -ItemType Directory -Path "backend\tests" -Force

New-Item -ItemType Directory -Path "frontend\public" -Force
New-Item -ItemType Directory -Path "frontend\src\components" -Force
New-Item -ItemType Directory -Path "frontend\src\pages" -Force
New-Item -ItemType Directory -Path "frontend\src\hooks" -Force
New-Item -ItemType Directory -Path "frontend\src\utils" -Force
New-Item -ItemType Directory -Path "frontend\src\styles" -Force

New-Item -ItemType Directory -Path "ml_logic\models" -Force
New-Item -ItemType Directory -Path "ml_logic\preprocessing" -Force
New-Item -ItemType Directory -Path "ml_logic\inference" -Force
New-Item -ItemType Directory -Path "ml_logic\audio_analysis" -Force

New-Item -ItemType Directory -Path "docs" -Force
New-Item -ItemType Directory -Path ".github\workflows" -Force
```

### Using Bash/Linux/Mac
```bash
# Navigate to project root
cd ~/path/to/Hackothan_Project

# Create main directories
mkdir -p backend/app/{routes,schemas,services,utils} backend/tests
mkdir -p frontend/public frontend/src/{components,pages,hooks,utils,styles}
mkdir -p ml_logic/{models,preprocessing,inference,audio_analysis}
mkdir -p docs .github/workflows
```

## Backend Setup
1. Navigate to `backend/` directory
2. Create Python virtual environment: `python -m venv venv`
3. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`

## Frontend Setup
1. Navigate to `frontend/` directory
2. Install dependencies: `npm install` or `yarn install`

## Environment Configuration
1. Create `.env` file in `backend/` with required variables:
   ```
   GOOGLE_API_KEY=your_gemini_api_key
   DATABASE_URL=your_database_url
   JWT_SECRET=your_secret_key
   ```

2. Create `.env.local` in `frontend/` with:
   ```
   REACT_APP_API_URL=http://localhost:8000/api
   ```
