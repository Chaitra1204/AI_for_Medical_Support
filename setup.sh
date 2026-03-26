#!/bin/bash

# ============================================================
# AI for Mental Health Support - Automated Setup Script (macOS/Linux)
# ============================================================

set -e  # Exit on error

echo ""
echo "===================================="
echo "Setting up AI for Mental Health Support"
echo "===================================="
echo ""

# Get the script's directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Create directory structure
echo "[STEP 1] Creating project directory structure..."
mkdir -p backend/app/{routes,schemas,services,utils,database}
mkdir -p backend/tests
mkdir -p frontend/{public,src/{components,pages,hooks,utils,styles}}
mkdir -p ml_logic/{models,preprocessing,inference,audio_analysis}
mkdir -p docs
mkdir -p .github/workflows

echo "[SUCCESS] Directories created!"
echo ""

# Setup backend
echo "[STEP 2] Setting up Python backend..."
cd backend

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file from template
if [ ! -f .env ]; then
    cp .env.example .env
    echo "[INFO] Created .env file - please edit with your Google API key"
fi

echo "[SUCCESS] Backend setup complete!"
echo ""

# Return to root and setup frontend
cd ..
echo "[STEP 3] Setting up React frontend..."
cd frontend

# Install Node dependencies
echo "Installing Node.js dependencies (this may take a few minutes)..."
npm install

# Create .env.local from template
if [ ! -f .env.local ]; then
    cp .env.example .env.local
    echo "[INFO] Created .env.local file"
fi

echo "[SUCCESS] Frontend setup complete!"
echo ""

cd ..

echo ""
echo "===================================="
echo "       SETUP COMPLETE!"
echo "===================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Edit backend/.env and add your Google Gemini API key:"
echo "   GOOGLE_API_KEY=your_api_key_here"
echo ""
echo "2. Start the backend server:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   uvicorn app.main:app --reload"
echo ""
echo "3. In another terminal, start the frontend:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "4. Open browser to http://localhost:5173"
echo ""
echo "5. API documentation: http://localhost:8000/docs"
echo ""
echo "For detailed instructions, see SETUP_INSTRUCTIONS.md"
echo ""
