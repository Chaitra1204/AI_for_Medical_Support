@echo off
REM ============================================================
REM AI for Mental Health Support - Automated Setup Script (Windows)
REM ============================================================

echo.
echo ====================================
echo Setting up AI for Mental Health Support
echo ====================================
echo.

REM Get the current directory
cd /d "%~dp0"

REM Create directory structure
echo [STEP 1] Creating project directory structure...
mkdir backend\app\routes
mkdir backend\app\schemas
mkdir backend\app\services
mkdir backend\app\utils
mkdir backend\app\database
mkdir backend\tests
mkdir frontend\public
mkdir frontend\src\components
mkdir frontend\src\pages
mkdir frontend\src\hooks
mkdir frontend\src\utils
mkdir frontend\src\styles
mkdir ml_logic\models
mkdir ml_logic\preprocessing
mkdir ml_logic\inference
mkdir ml_logic\audio_analysis
mkdir docs
mkdir .github\workflows

echo [SUCCESS] Directories created!
echo.

REM Setup backend
echo [STEP 2] Setting up Python backend...
cd backend

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Create .env file from template
if not exist .env (
    copy .env.example .env
    echo [INFO] Created .env file - please edit with your Google API key
)

echo [SUCCESS] Backend setup complete!
echo.

REM Return to root and setup frontend
cd ..
echo [STEP 3] Setting up React frontend...
cd frontend

REM Install Node dependencies
echo Installing Node.js dependencies (this may take a few minutes)...
call npm install

REM Create .env.local from template
if not exist .env.local (
    copy .env.example .env.local
    echo [INFO] Created .env.local file
)

echo [SUCCESS] Frontend setup complete!
echo.

cd ..

echo.
echo ====================================
echo       SETUP COMPLETE!
echo ====================================
echo.
echo Next steps:
echo.
echo 1. Edit backend\.env and add your Google Gemini API key:
echo    GOOGLE_API_KEY=your_api_key_here
echo.
echo 2. Start the backend server:
echo    cd backend
echo    venv\Scripts\activate
echo    uvicorn app.main:app --reload
echo.
echo 3. In another terminal, start the frontend:
echo    cd frontend
echo    npm run dev
echo.
echo 4. Open browser to http://localhost:5173
echo.
echo 5. API documentation: http://localhost:8000/docs
echo.
echo For detailed instructions, see SETUP_INSTRUCTIONS.md
echo.
pause
