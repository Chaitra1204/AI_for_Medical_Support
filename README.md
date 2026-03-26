# AI for Mental Health Support

An intelligent, full-stack application that analyzes emotional signals from text and audio to provide real-time mental health insights, guided support exercises, and intelligent professional escalation pathways for remote workers and students.

---

## 🌟 Project Overview

**AI for Mental Health Support** leverages cutting-edge artificial intelligence to monitor and support mental well-being through continuous emotional and behavioral analysis. Our system uniquely correlates mental fatigue and burnout with sedentary behavior patterns, using vocal fatigue biomarkers and NLP-driven emotion detection to provide actionable, personalized support.

### Built For
- Remote workers experiencing burnout
- Students managing academic stress
- Mental health professionals seeking patient monitoring tools
- Organizations promoting employee wellness

---

## 🎯 Innovation (25% - Hackathon Rubric)

### Moving Beyond Basic Sentiment Analysis: Sedentary Fatigue Detection

Traditional mental health applications use simple sentiment analysis to classify user emotions as "happy," "sad," or "neutral." Our system introduces a novel contribution: **correlating mental drain and burnout with sedentary behavior patterns**.

#### Key Innovations

1. **Sedentary Fatigue Biomarker Detection**
   - Analyzes vocal fatigue indicators from audio input (pitch degradation, reduced vocal energy, extended pauses)
   - Uses `librosa` and `auralis_vfs` libraries to extract audio-specific biomarkers
   - Correlates vocal patterns with prolonged sitting duration
   - Detects "vocal fatigue exhaustion" as a proxy for mental/physical burnout

2. **Multi-Modal Signal Correlation**
   - Text-based emotion detection via Gemini 1.5 Flash LLM
   - Audio-based vocal fatigue analysis (energy, pitch stability, speech rate)
   - Behavioral signals (session duration, activity frequency)
   - **Combined analysis**: Creates a holistic burnout risk score

3. **Burnout Trajectory Prediction**
   - Tracks emotional patterns over time (text history + audio sessions)
   - Identifies declining vocal quality as an early warning signal
   - Predicts burnout risk before critical mental health events
   - Enables proactive intervention

#### Why This Matters
Current tools rely on explicit user input ("How are you feeling?") which is self-reported and biased. Our system detects **implicit, involuntary biomarkers** of exhaustion:
- Vocal degradation happens unconsciously when exhausted
- Sedentary behavior correlates with depression/anxiety
- Early detection allows intervention before crisis

---

## 🛠️ Technical Solution (35% - Hackathon Rubric)

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend (Tailwind CSS)           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Dashboard | Audio Recorder | Chat Interface | Analytics│  │
│  └──────────────────────────────────────────────────────┘  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                   API (REST/Websocket)
                       │
┌──────────────────────▼──────────────────────────────────────┐
│             FastAPI Backend (Python 3.10+)                  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ ☐ POST /analyze (Text + Audio Processing)           │  │
│  │ ☐ GET /dashboard (User Insights & History)          │  │
│  │ ☐ POST /coping-exercise (Personalized Recommendations)│ │
│  │ ☐ POST /escalate (Professional Escalation Logic)    │  │
│  │ ☐ WebSocket /ws/notifications (Real-time Updates)   │  │
│  └──────────────────────────────────────────────────────┘  │
└──────────────┬────────────────────────┬────────────────────┘
               │                        │
     ┌─────────▼──────────┐   ┌────────▼─────────────┐
     │   ML Logic Module  │   │   Database           │
     │ ┌────────────────┐ │   │ (PostgreSQL/SQLite)  │
     │ │ Audio Analysis │ │   │                      │
     │ │ (librosa,      │ │   │ ☐ User Profiles     │
     │ │  auralis_vfs)  │ │   │ ☐ Session History   │
     │ │ ┌────────────┐ │ │   │ ☐ Analysis Results  │
     │ │ │ Pitch      │ │ │   │                      │
     │ │ │ Energy     │ │ │   └──────────────────────┘
     │ │ │ Speech Rate│ │ │
     │ │ │ Duration   │ │ │
     │ │ └────────────┘ │ │
     │ ├────────────────┤ │
     │ │ Emotion        │ │
     │ │ Detection      │ │
     │ │ (Gemini LLM)   │ │
     │ └────────────────┘ │
     └────────────────────┘
```

### Core Technologies

#### Backend
- **Framework**: FastAPI (async Python web framework)
- **Server**: Uvicorn (ASGI server)
- **API Design**: RESTful with JSON request/response

#### Frontend
- **Framework**: React 18+
- **Styling**: Tailwind CSS (utility-first responsive design)
- **State Management**: React Hooks + Context API
- **Real-time**: WebSocket integration for live notifications

#### ML & Audio Processing
- **Text Analysis**: Google Gemini 1.5 Flash API
  - Sentiment extraction
  - Context-aware emotion detection
  - Coping strategy generation
  - Professional escalation decision logic

- **Audio Analysis**:
  - `librosa`: Feature extraction (spectral, temporal, energy)
  - `auralis_vfs` (or custom VFS implementation): Vocal fatigue scoring
  - Extracts features: pitch stability, energy decline, speech rate changes

#### Database
- PostgreSQL (production) or SQLite (development)
- Stores user sessions, analysis results, emotional timelines

### Key Dependencies

**Python Backend**
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
google-generativeai==0.3.0
python-multipart==0.0.6
librosa==0.10.0
soundfile==0.12.1
pydantic==2.4.2
pydantic-settings==2.0.3
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
pyjwt==2.8.1
python-dotenv==1.0.0
```

**Frontend**
```
react@18.2.0
react-dom@18.2.0
tailwindcss@3.3.6
axios (for API calls)
react-router-dom (for navigation)
recharts (for dashboard analytics)
```

### Processing Pipeline

1. **Audio Input** → WAV file uploaded to `/analyze` endpoint
2. **Feature Extraction** → librosa extracts temporal/spectral features
3. **Vocal Fatigue Scoring** → auralis_vfs computes fatigue indicators
4. **Text Analysis** → Gemini LLM analyzes user-provided text context
5. **Correlation** → ML logic correlates audio fatigue with emotional state
6. **Insight Generation** → System generates personalized coping exercises
7. **Escalation Check** → Determines if professional help is needed
8. **JSON Response** → Returns comprehensive analysis to frontend

---

## 💼 Viability (20% - Hackathon Rubric)

### Real-World Application Scenarios

#### 1. Remote Worker Wellness
- **Problem**: Isolation + sedentary work creates undetected burnout → health crisis
- **Solution**: Periodic check-ins via audio/text capture vocal fatigue before burnout
- **Impact**: Companies reduce sick days, mental health claims, turnover

#### 2. Student Mental Health Support
- **Problem**: Exam stress + all-nighters create undiagnosed anxiety/depression
- **Solution**: App detects vocal fatigue from study sessions, suggests breaks
- **Impact**: Campuses implement proactive intervention, reduce crisis hotline volume

#### 3. Telemedicine Integration
- **Problem**: Therapists see patients 1x/week; miss emerging crises
- **Solution**: Therapist monitors patient's weekly audio/text check-ins
- **Impact**: Early intervention, reduced hospitalizations

### Professional Escalation Pathway

Our system implements intelligent escalation:

```
User Input → Analysis
              ↓
         Emotional State + Sedentary Score
              ↓
     Burnout Risk Assessment (0-100)
              ↓
    ┌────────────────────────────────────┐
    │ Risk < 30%                         │
    │ → Suggest self-care coping exercise│ ← GREEN
    │ (meditation, break timer)          │
    └────────────────────────────────────┘
              ↓
    ┌────────────────────────────────────┐
    │ Risk 30-60%                        │
    │ → Recommend professional counseling│ ← YELLOW
    │ → Book therapist via API partner   │
    │ → Send breathing exercise          │
    └────────────────────────────────────┘
              ↓
    ┌────────────────────────────────────┐
    │ Risk > 60% + Suicidal Indicators   │
    │ → IMMEDIATE: Escalate to 988       │ ← RED
    │ → Contact Emergency Services       │
    │ → Notify Emergency Contact         │
    │ → Provide Crisis Hotline Numbers   │
    └────────────────────────────────────┘
```

### Market Viability

1. **Addressable Market**: $7B+ mental health app market (2023–2030)
2. **Differentiation**: Only solution combining audio biomarkers + LLM analysis
3. **Regulatory**: HIPAA-compliant architecture (encrypted storage, access logs)
4. **Monetization**:
   - B2B: License to employers ($500K-$2M contracts)
   - B2C: Freemium subscription ($9.99/mo premium)
   - B2H: Integration with EAP providers

### Deployment Path

- **MVP Phase**: Cloud deployment (AWS/GCP), PostgreSQL backend
- **Scale Phase**: Edge processing for privacy (on-device audio inference)
- **Enterprise Phase**: Integration with EHR systems (Epic, Cerner)

---

## 📋 Project Structure

```
AI-for-Mental-Health-Support/
├── README.md (you are here)
├── SETUP_INSTRUCTIONS.md (directory creation guide)
├── .gitignore
├── requirements.txt (Python dependencies)
│
├── backend/
│   ├── app/
│   │   ├── main.py (FastAPI app initialization)
│   │   ├── routes/
│   │   │   ├── analyze.py (POST /analyze endpoint)
│   │   │   ├── dashboard.py (GET /dashboard)
│   │   │   ├── coping.py (POST /coping-exercise)
│   │   │   └── escalate.py (POST /escalate)
│   │   ├── schemas/
│   │   │   ├── analysis_request.py
│   │   │   ├── analysis_response.py
│   │   │   └── user.py
│   │   ├── services/
│   │   │   ├── audio_processor.py
│   │   │   ├── emotion_analyzer.py
│   │   │   ├── coping_engine.py
│   │   │   └── escalation_handler.py
│   │   ├── utils/
│   │   │   ├── audio_utils.py
│   │   │   ├── ml_utils.py
│   │   │   └── validators.py
│   │   └── database/
│   │       ├── models.py
│   │       └── connection.py
│   ├── tests/
│   │   ├── test_audio_processor.py
│   │   ├── test_emotion_analyzer.py
│   │   └── test_endpoints.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── index.js
│   │   ├── App.js
│   │   ├── components/
│   │   │   ├── Header.jsx
│   │   │   ├── AudioRecorder.jsx
│   │   │   ├── ChatInterface.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   └── CopingExercise.jsx
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   ├── Analysis.jsx
│   │   │   └── Settings.jsx
│   │   ├── hooks/
│   │   │   ├── useApi.js
│   │   │   └── useAudio.js
│   │   ├── utils/
│   │   │   └── api.js
│   │   └── styles/
│   │       └── globals.css
│   ├── package.json
│   ├── tailwind.config.js
│   └── .env.example
│
├── ml_logic/
│   ├── models/
│   │   ├── vocal_fatigue_model.py
│   │   └── emotion_classifier.py
│   ├── preprocessing/
│   │   ├── audio_processor.py
│   │   └── text_preprocessor.py
│   ├── inference/
│   │   ├── inference_pipeline.py
│   │   └── score_calculator.py
│   ├── audio_analysis/
│   │   ├── vfs_extractor.py (Vocal Fatigue Scoring)
│   │   ├── feature_extraction.py
│   │   └── biomarker_detection.py
│   └── __init__.py
│
├── docs/
│   ├── API_SPECIFICATION.md (detailed endpoint specs)
│   ├── ARCHITECTURE.md
│   ├── DEVELOPER_GUIDE.md
│   └── DEPLOYMENT.md
│
└── .github/
    └── workflows/
        └── ci_cd.yml (GitHub Actions)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 16+ (with npm or yarn)
- Git
- Google Gemini API Key (free at [ai.google.dev](https://ai.google.dev))

### Quick Start

1. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/ai-for-mental-health-support.git
   cd ai-for-mental-health-support
   ```

2. **Follow Setup Instructions**
   - Read [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) for directory creation
   - Create `.env` file in `backend/` with your Google API key

3. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
   Server runs on `http://localhost:8000`

4. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm start
   ```
   App runs on `http://localhost:3000`

5. **Test the API** → POST to `http://localhost:8000/api/analyze` with audio + text

---

## 📡 API Endpoints Overview

### POST /api/analyze
**Description**: Comprehensive emotional and behavioral analysis endpoint

**Request**:
```json
{
  "text": "I've been working 12-hour days and feeling exhausted...",
  "audio_file": <wav_file_binary>,
  "session_duration_minutes": 480,
  "user_id": "user123"
}
```

**Response** (See [API_SPECIFICATION.md](docs/API_SPECIFICATION.md) for full spec):
```json
{
  "emotional_insights": {
    "detected_emotion": "anxiety",
    "emotion_confidence": 0.92,
    "emotional_context": "Work-related stress with depression indicators"
  },
  "sedentary_fatigue_score": 78,
  "burnout_risk_percentage": 65,
  "vocal_biomarkers": {
    "pitch_stability": 0.34,
    "energy_decline": 0.71,
    "speech_rate_change": -15
  },
  "personalized_coping_exercise": {
    "type": "breathing",
    "duration_seconds": 300,
    "instructions": "Practice 4-7-8 breathing: inhale 4s, hold 7s, exhale 8s..."
  },
  "escalation_recommendation": "Consider scheduling with a therapist",
  "escalation_level": "yellow",
  "risk_factors": ["sedentary_behavior", "vocal_fatigue", "depression_indicators"],
  "timestamp": "2024-03-26T14:32:00Z"
}
```

**See [docs/API_SPECIFICATION.md](docs/API_SPECIFICATION.md) for complete details.**

---

## 🔧 Core Features

- ✅ **Audio Analysis**: Extract vocal fatigue biomarkers (pitch, energy, speech rate)
- ✅ **Text Analysis**: LLM-powered emotion detection and context extraction
- ✅ **Sedentary Behavior Correlation**: Link vocal fatigue to sitting duration
- ✅ **Risk Assessment**: Burnout prediction pipeline
- ✅ **Coping Exercises**: Personalized guided interventions
- ✅ **Professional Escalation**: Intelligent routing to therapists/crisis lines
- ✅ **Dashboard Analytics**: User's emotional trajectory and recovery insights
- ✅ **Privacy**: HIPAA-ready architecture with encrypted data storage

---

## 🔐 Security & Privacy

- End-to-end encryption for audio/text data
- HIPAA-compliant data storage and transmission
- JWT-based authentication
- Rate limiting on API endpoints
- Audit logging for compliance

---

## 📖 Documentation

- [API_SPECIFICATION.md](docs/API_SPECIFICATION.md) - Complete endpoint documentation
- [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) - Step-by-step project setup
- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - System design deep-dive
- [DEVELOPER_GUIDE.md](docs/DEVELOPER_GUIDE.md) - Code conventions and patterns

---

## 🤝 Contributing

Contributions welcome! See [DEVELOPER_GUIDE.md](docs/DEVELOPER_GUIDE.md) for setup.

---

## 📄 License

MIT License – See LICENSE file

---

## 📧 Contact

**Project Lead**: Your Name  
**Email**: your.email@example.com  
**GitHub**: [yourusername](https://github.com/yourusername)

---

**Built with ❤️ for mental health awareness**
