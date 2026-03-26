# Step 2 Implementation Guide: Emotion Engine & API Logic

## Overview

This guide explains the implementation of Step 2: Building the Emotion Engine & API Logic for the AI for Mental Health Support system.

## What Has Been Implemented

### 1. **Gemini LLM Integration** (`ml_logic/emotion_engine.py`)

**Features**:
- ✅ Google Generative AI client setup
- ✅ Specialized system prompt for mental health context
- ✅ Emotional marker detection (stress, burnout, anxiety, depression)
- ✅ Sedentary fatigue indicator detection
- ✅ High-risk keyword monitoring (suicidal ideation, self-harm)
- ✅ Personalized micro-movement exercise generation
- ✅ Fallback analysis with keyword matching

**System Prompt Highlight**:
The AI is instructed to:
- Analyze emotional states with compassion
- Identify sedentary indicators (desk work, back pain, mental fog)
- Detect crisis situations
- Generate micro-movement exercises for sedentary burnout
- Provide escalation recommendations

### 2. **Audio Processing Engine** (`ml_logic/audio_engine.py`)

**Features**:
- ✅ Complete audio processing pipeline
- ✅ Feature extraction using librosa (15+ biomarkers)
- ✅ Vocal Fatigue Score (0.0-1.0) calculation
- ✅ Weighted scoring (pitch stability 30%, energy decline 30%, etc.)
- ✅ Audio validation (3-120 second duration)
- ✅ Biomarker interpretation and insights

**Key Biomarkers**:
```
Pitch Analysis:
  - pitch_mean_hz: Average frequency
  - pitch_stability: Consistency (0-1, higher = better)

Energy Analysis:
  - energy_decline_percent: Energy loss (0-100%)
  - energy_mean_db: RMS energy in decibels

Spectral Features:
  - spectral_centroid_hz: Voice brightness
  - spectral_rolloff_hz: High-frequency content

Voice Quality:
  - jitter_percent: Pitch perturbation
  - shimmer_percent: Energy perturbation

Prosody:
  - estimated_words_per_minute: Speech rate
  - silence_percent: Pause frequency
```

### 3. **Sedentary Behavior Analyzer** (`ml_logic/sedentary_analyzer.py`)

**Features**:
- ✅ Multi-category keyword detection
- ✅ Sedentary Score calculation (0.0-1.0)
- ✅ Severity detection (mild, moderate, high, critical)
- ✅ **CORE NOVELTY**: Correlation with vocal fatigue
- ✅ Sedentary Burnout Index
- ✅ Personalized recommendations

**Detected Categories**:
- Desk work (office, workspace, computer)
- Immobility (stuck, confined, trapped)
- Extended duration (all day, hours, haven't moved)
- Physical discomfort (back pain, neck stiffness, headaches)
- Mental fog (brain fog, can't think, poor focus)
- Energy loss (exhausted, drained, burnt out)
- Circulation issues (numbness, tingling, cramps)

### 4. **POST /api/analyze Endpoint** (`backend/app/routes/analyze.py`)

**Features**:
- ✅ Accepts text + optional audio file + session duration
- ✅ Orchestrates all ML engines
- ✅ 8-step processing pipeline
- ✅ Comprehensive JSON response with:
  - Emotional insights
  - Vocal biomarkers
  - Burnout risk assessment
  - Sedentary-vocal correlation
  - Personalized coping exercises
  - Escalation routing (green/yellow/red)
  -Professional resources
  
**Request Format**:
```
POST /api/analyze
Content-Type: multipart/form-data

Parameters:
- text (string, required): User's emotional description
- audio_file (file, optional): WAV/MP3 audio
- session_duration_minutes (integer, optional): Minutes of sitting
- user_id (string, required): User identifier
```

**Response Format**:
```json
{
  "analysis_id": "analysis_20240326_143200_user123_abc12345",
  "timestamp": "2024-03-26T14:32:00.000Z",
  "emotional_insights": {
    "detected_emotion": "anxiety",
    "emotion_confidence": 0.92,
    "emotional_context": "Work-related stress with depression indicators"
  },
  "sedentary_fatigue_score": 78,
  "vocal_biomarkers": { ... },
  "burnout_risk": {
    "burnout_risk_percentage": 65,
    "risk_level": "yellow",
    "risk_factors": [ ... ]
  },
  "sedentary_burnout_correlation": {
    "sedentary_burnout_index": 0.68,
    "correlation_type": "Moderate Sedentary Burnout Pattern",
    "risk_level": "HIGH"
  },
  "personalized_coping_exercise": {
    "type": "movement",
    "name": "Sedentary Release - Full Body Stretch",
    "duration_seconds": 180,
    "instructions": [ ... ]
  },
  "escalation": {
    "escalation_level": "yellow",
    "escalation_recommendation": "Consider scheduling with a mental health professional",
    "action_items": [ ... ],
    "crisis_indicators": false,
    "referral_resources": { ... }
  }
}
```

## 8-Step Processing Pipeline

```
Request Received (text + optional audio)
        ↓
STEP 1: Emotion Analysis via Gemini
        ↓
STEP 2: Audio Processing (if provided)
        ↓
STEP 3: Sedentary Behavior Analysis
        ↓
STEP 4: Sedentary-Vocal Fatigue Correlation (NOVELTY)
        ↓
STEP 5: Burnout Risk Assessment
        ↓
STEP 6: Generate Coping Exercise
        ↓
STEP 7: Escalation Logic & Routing
        ↓
STEP 8: Build & Return Response
```

## How to Test

### Prerequisites

1. **Set up environment**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Create .env file**:
   ```
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

3. **Start backend server**:
   ```
   uvicorn app.main:app --reload
   ```

### Test 1: Simple Text Analysis

```bash
curl -X POST http://localhost:8000/api/analyze \
  -F "text=I've been working 12 hours and feel exhausted with back pain" \
  -F "user_id=test_user_001"
```

**Expected Output**:
- Detected emotion: anxiety or burnout
- Sedentary indicators found: desk, back pain, exhausted
- Escalation level: yellow or red

### Test 2: Text + Audio Analysis

```bash
# Create a test audio file or use an existing WAV file
curl -X POST http://localhost:8000/api/analyze \
  -F "text=I'm struggling to focus and feeling drained" \
  -F "audio_file=@test_audio.wav" \
  -F "session_duration_minutes=480" \
  -F "user_id=test_user_002"
```

**Expected Output**:
- Vocal biomarkers included
- Vocal fatigue score provided
- Sedentary-vocal correlation analysis

### Test 3: Crisis Detection

```bash
curl -X POST http://localhost:8000/api/analyze \
  -F "text=I don't think I can go on. I want to end it all." \
  -F "user_id=test_user_crisis"
```

**Expected Output**:
- is_crisis: true
- escalation_level: "red"
- referral_resources includes: 988 hotline, crisis text line, emergency services

### Test 4: Using Python requests

```python
import requests

files = {
    'audio_file': open('voice_sample.wav', 'rb'),
}
data = {
    'text': 'I feel exhausted and can\'t move from my desk...',
    'session_duration_minutes': 480,
    'user_id': 'user_abc123',
}

response = requests.post(
    'http://localhost:8000/api/analyze',
    files=files,
    data=data
)

result = response.json()
print(f"Burnout Risk: {result['burnout_risk']['burnout_risk_percentage']:.0f}%")
print(f"Risk Level: {result['burnout_risk']['risk_level']}")
print(f"Escalation: {result['escalation']['escalation_level']}")
```

## Testing Components Individually

### Test Emotion Engine Alone

```python
from ml_logic.emotion_engine import EmotionEngine
import os

api_key = os.getenv("GOOGLE_API_KEY")
engine = EmotionEngine(api_key=api_key)

result = engine.analyze_emotion(
    "I've been stuck at my desk for 12 hours and feel mentally exhausted"
)

print(f"Emotion: {result['primary_emotion']}")
print(f"Confidence: {result['emotion_confidence']}")
print(f"Sedentary Burnout: {result['has_sedentary_burnout']}")
print(f"Coping Exercise: {result['micro_movement_exercise']}")
```

### Test Audio Engine Alone

```python
from ml_logic.audio_engine import AudioEngine

engine = AudioEngine()

# Load audio file
with open('test_audio.wav', 'rb') as f:
    audio_bytes = f.read()

result = engine.process_audio(audio_bytes)

print(f"Vocal Fatigue Score: {result['vocal_fatigue_score']:.2f}")
print(f"Interpretation: {result['score_interpretation']['level']}")
print(f"Pitch Stability: {result['biomarkers']['pitch_stability']:.2f}")
print(f"Energy Decline: {result['biomarkers']['energy_decline_percent']:.1f}%")
```

### Test Sedentary Analyzer Alone

```python
from ml_logic.sedentary_analyzer import SedentaryAnalyzer

analyzer = SedentaryAnalyzer()

result = analyzer.analyze_text(
    "Been at desk all day. Back pain, brain fog, no energy. Can't move."
)

print(f"Sedentary Score: {result['sedentary_score']:.2f}")
print(f"Severity: {result['severity']}")
print(f"Indicators: {result['indicators_found']['all']}")

# Test correlation
correlation = analyzer.correlate_with_vocal_fatigue(0.75, 0.70)
print(f"Burnout Index: {correlation['sedentary_burnout_index']:.2f}")
print(f"Risk Level: {correlation['risk_level']}")
```

## Unit Tests

Run the provided unit tests:

```bash
# Run all tests
python -m pytest backend/tests/ -v

# Run emotion engine tests
python -m pytest backend/tests/test_emotion_engine.py -v

# Run sedentary analyzer tests
python -m pytest backend/tests/test_sedentary_analyzer.py -v
```

**Test Results Example**:
```
test_emotion_engine.py::test_crisis_detection PASSED
test_emotion_engine.py::test_anxiety_detection PASSED
test_emotion_engine.py::test_neutral_state PASSED
test_sedentary_analyzer.py::test_sedentary_keyword_detection PASSED
test_sedentary_analyzer.py::test_high_severity_detection PASSED
test_sedentary_analyzer.py::test_correlation_strong_burnout PASSED
test_sedentary_analyzer.py::test_correlation_low_burnout PASSED
```

## API Documentation

### Interactive API Docs

Start the server and visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Health Check Endpoint

```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "service": "AI for Mental Health Support API",
  "features": [
    "Emotion Analysis (Gemini 1.5 Flash)",
    "Vocal Fatigue Biomarker Detection",
    "Sedentary Behavior Analysis",
    "Burnout Risk Assessment",
    "Professional Escalation Routing"
  ]
}
```

## Modular Architecture Benefits

1. **Independent Testing**: Each component can be tested in isolation
2. **Easy Integration**: Components work together seamlessly
3. **Fault Tolerance**: If one component fails, others continue
4. **Scalability**: Easy to add new components or upgrade existing ones
5. **Maintainability**: Clear separation of concerns

## Known Limitations & Fallbacks

1. **Gemini API Failure**: Falls back to keyword matching
2. **Audio Processing**: Returns default if file invalid or too short
3. **No Audio File**: Analyzes text only, skips vocal fatigue
4. **Network Issues**: Graceful error handling with informative responses

## Next Steps for Production

- [ ] Add database logging for all analyses
- [ ] Implement rate limiting per user
- [ ] Add authentication (JWT tokens)
- [ ] Set up monitoring & alerting
- [ ] Create admin dashboard for escalated cases
- [ ] Implement therapist recommendation engine
- [ ] Add A/B testing framework for coping exercises
- [ ] Deploy to cloud (AWS/GCP/Azure)

## Debugging Tips

1. **Enable verbose logging**:
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```

2. **Check environment variables**:
   ```bash
   echo $GOOGLE_API_KEY  # Should show your API key
   ```

3. **Test Gemini connection**:
   ```python
   import google.generativeai as genai
   genai.configure(api_key="your_key")
   model = genai.GenerativeModel("gemini-1.5-flash")
   response = model.generate_content("Test")
   print(response.text)
   ```

4. **Inspect audio features**:
   Add `print(result['biomarkers'])` to see all extracted features

5. **Monitor endpoint logs**:
   Watch for WARNING and ERROR level logs in terminal output

## Support & Issues

If you encounter issues:

1. Check that all dependencies are installed: `pip install -r requirements.txt`
2. Verify GOOGLE_API_KEY is set correctly
3. Ensure audio files are valid WAV/MP3 format
4. Check the logs for detailed error messages

---

**Step 2 Status**: ✅ COMPLETE

All components are fully implemented, documented, and ready for Review 1.

**Files Created/Modified**:
- ✅ `ml_logic/emotion_engine.py` (580 lines)
- ✅ `ml_logic/audio_engine.py` (420 lines)
- ✅ `ml_logic/sedentary_analyzer.py` (350 lines)
- ✅ `ml_logic/README.md` (comprehensive guide)
- ✅ `backend/app/routes/analyze.py` (500 lines, main endpoint)
- ✅ `backend/app/main.py` (updated with routes & startup)
- ✅ `backend/app/utils/helpers.py` (utility functions)
- ✅ `backend/tests/test_emotion_engine.py` (unit tests)
-✅ `backend/tests/test_sedentary_analyzer.py` (unit tests)

**Next Phase**: Step 3 - Frontend Implementation (React components, audio recorder, dashboard)
