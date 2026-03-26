# ML Logic Module - Mental Health Support System

## Overview

The `ml_logic` module contains the core AI and ML components for analyzing mental health markers and detecting burnout.

## Components

### 1. **emotion_engine.py** - Gemini LLM Integration
**Purpose**: Analyze user text for emotional markers and mental health indicators

**Key Features**:
- Integrates Google Gemini 1.5 Flash for natural language understanding
- Specialized system prompt for mental health context
- Detects emotional states: anxiety, depression, stress, burnout, etc.
- Identifies high-risk keywords (suicidal ideation, self-harm)
- Detects sedentary behavior indicators (mentions of desk work, physical discomfort)
- Generates personalized coping strategies
- Fallback analysis with keyword matching if API fails

**Key Classes**:
- `EmotionEngine`: Main class for emotion analysis
  - `analyze_emotion(user_text)`: Returns emotional insights, coping strategies, escalation flags
  - `_validate_response()`: Ensures completeness of LLM output
  - `_fallback_analysis()`: Safe fallback using keyword matching

**High-Risk Keywords Monitored**:
- Suicidal ideation: "suicide", "kill myself", "end it", "better off dead"
- Self-harm: "cutting", "self-harm", "hurt myself"
- Crisis: "desperate", "can't handle", "falling apart"

**Sedentary Indicators Detected**:
- "desk", "stuck", "can't move", "back pain", "brain fog", "mental fog"

### 2. **audio_engine.py** - Vocal Fatigue Biomarker Detection
**Purpose**: Extract audio features indicative of vocal fatigue and burnout

**Key Features**:
- Feature extraction using librosa (MFCC, spectral, prosody analysis)
- Vocal Fatigue Score (0.0-1.0) based on:
  - Pitch stability (healthy: >0.65, fatigued: <0.3)
  - Energy decline (% reduction from first half to second half)
  - Spectral degradation (loss of high frequencies)
  - Voice quality (jitter and shimmer estimates)
- Supports WAV, MP3, FLAC audio formats
- Duration validation (3-120 seconds)
- Comprehensive biomarker extraction

**Key Classes**:
- `AudioEngine`: Main class for audio analysis
  - `process_audio(audio_bytes, filename)`: Complete audio pipeline
  - `extract_features(audio_data, sr)`: Extracts ~15 different biomarkers
  - `_calculate_vocal_fatigue_score()`: Weighted scoring algorithm

**Example Biomarkers Extracted**:
```
- pitch_mean_hz: Average fundamental frequency
- pitch_stability: Consistency of pitch (0-1)
- energy_decline_percent: Energy loss over time
- spectral_centroid_hz: Brightness of voice
- jitter_percent: Pitch perturbation
- shimmer_percent: Energy perturbation
- estimated_words_per_minute: Speech rate
```

**Scoring Weights**:
- Pitch stability (30%): Unstable voice = vocal strain
- Energy decline (30%): Energy loss = fatigue
- Spectral degradation (20%): High-freq loss = tiredness
- Voice quality (20%): Jitter/shimmer = strain

### 3. **sedentary_analyzer.py** - Physical Stagnation Detection
**Purpose**: Detect sedentary behavior and physical strain through text analysis

**Key Features**:
- Multi-category keyword detection:
  - Desk work (office, workspace, computer)
  - Immobility (stuck, can't move, trapped, confined)
  - Extended duration (all day, hours, haven't moved)
  - Physical discomfort (back pain, neck stiffness, headaches)
  - Mental fog (brain fog, can't think, hard to focus)
  - Energy loss (exhausted, drained, burnt out)
  - Circulation issues (numbness, tingling, cramps)
- Severity detection (mild, moderate, high, critical)
- Sedentary Score (0.0-1.0)

**Core Novelty: Sedentary Burnout Correlation**
- Correlates sedentary score with vocal fatigue score
- Creates "Sedentary Burnout Index"
- Combined assessment = more accurate burnout detection
- Risk levels: LOW, MODERATE, HIGH, CRITICAL

**Key Classes**:
- `SedentaryAnalyzer`: Main class
  - `analyze_text(text)`: Detects sedentary indicators
  - `correlate_with_vocal_fatigue()`: **NOVELTY FEATURE** - combines text + audio signals
  - `_detect_severity()`: Determines risk severity level

## Data Flow

```
User Input (text + optional audio)
        ↓
┌───────────────────────────────────────┐
│ STEP 1: Emotion Analysis              │
│ emotion_engine.analyze_emotion()      │
│ → emotional_insights                  │
│ → stress_level, is_crisis             │
│ → coping_strategy                     │
└───────────────────────────────────────┘
        ↓
┌───────────────────────────────────────┐
│ STEP 2: Audio Processing (if provided)│
│ audio_engine.process_audio()          │
│ → vocal_fatigue_score (0-1)           │
│ → biomarkers (pitch, energy, etc.)    │
└───────────────────────────────────────┘
        ↓
┌───────────────────────────────────────┐
│ STEP 3: Sedentary Analysis            │
│ sedentary_analyzer.analyze_text()     │
│ → sedentary_score (0-1)               │
│ → indicators_found                    │
│ → severity                            │
└───────────────────────────────────────┘
        ↓
┌───────────────────────────────────────┐
│ STEP 4: CORE NOVELTY                  │
│ correlate_with_vocal_fatigue()        │
│ → sedentary_burnout_index             │
│ → correlation_type                    │
│ → risk_level (CRITICAL/HIGH/MOD/LOW)  │
└───────────────────────────────────────┘
        ↓
```

## Integration with FastAPI Backend

### In `/app/routes/analyze.py`:
1. **Initialize engines at startup**:
   ```python
   emotion_engine = EmotionEngine()
   audio_engine = AudioEngine()
   sedentary_analyzer = SedentaryAnalyzer()
   ```

2. **Process request**:
   ```python
   emotion_result = emotion_engine.analyze_emotion(text)
   audio_analysis = audio_engine.process_audio(audio_bytes)
   sedentary_analysis = sedentary_analyzer.analyze_text(text)
   correlation = sedentary_analyzer.correlate_with_vocal_fatigue(
       sedentary_score, vocal_fatigue_score
   )
   ```

3. **Return comprehensive analysis** with emotional insights, biomarkers, burnout risk, escalation flags

## Testing

Unit tests are provided for each component:

```bash
# Run all tests
python -m pytest backend/tests/ -v

# Run specific test
python -m pytest backend/tests/test_emotion_engine.py -v
```

**Test Coverage**:
- `test_emotion_engine.py`: Crisis/anxiety detection, emotional classification
- `test_sedentary_analyzer.py`: Keyword detection, severity assessment, correlation logic

## Configuration

### Environment Variables Required
- `GOOGLE_API_KEY`: Google Generative AI API key for Gemini access

### Audio Settings
- Sample rate: 16 kHz (optimal for speech)
- Minimum duration: 3 seconds
- Maximum duration: 120 seconds
- Supported formats: WAV, MP3, FLAC

## Modular Design for Testing

Each component is independently testable:

### Emotion Engine
```python
from ml_logic.emotion_engine import EmotionEngine

engine = EmotionEngine()
result = engine.analyze_emotion("I'm feeling anxious")
print(result["primary_emotion"])  # "anxiety"
print(result["is_crisis"])  # False/True
```

### Audio Engine
```python
from ml_logic.audio_engine import AudioEngine

engine = AudioEngine()
result = engine.process_audio(audio_bytes)
print(result["vocal_fatigue_score"])  # 0.0-1.0
print(result["biomarkers"])  # Dict with all features
```

### Sedentary Analyzer
```python
from ml_logic.sedentary_analyzer import SedentaryAnalyzer

analyzer = SedentaryAnalyzer()
result = analyzer.analyze_text("Stuck at desk, back pain")
print(result["sedentary_score"])  # 0.0-1.0
print(result["severity"])  # "mild", "moderate", "high", "critical"

# Correlation
correlation = analyzer.correlate_with_vocal_fatigue(0.7, 0.65)
print(correlation["risk_level"])  # "CRITICAL", "HIGH", etc.
```

## Error Handling

All engines include:
- **Graceful fallbacks**: If API fails, keyword matching provides basic analysis
- **Input validation**: Audio duration, file formats, text length
- **Error logging**: Detailed logs for debugging and monitoring
- **Default values**: Safe defaults when processing fails

## Future Enhancements

- [ ] Integration with auralis_vfs for more precise vocal fatigue scoring
- [ ] Multi-language support for emotional analysis
- [ ] Custom ML models for burnout prediction
- [ ] Integration with EHR systems for therapist recommendations
- [ ] Real-time trend analysis dashboard

---

**Module Version**: 2.0  
**Last Updated**: March 2024  
**Status**: Production Ready
