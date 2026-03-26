# API Specification: AI for Mental Health Support

**Version**: 1.0  
**Base URL**: `http://localhost:8000/api` (development) | `https://api.mentalhealth.app/api` (production)  
**Protocol**: HTTP/REST with JSON payloads  
**Authentication**: JWT Bearer Token (header: `Authorization: Bearer <token>`)

---

## Endpoint: POST /analyze

### Purpose
Core endpoint for comprehensive emotional and behavioral analysis. Accepts text input and audio files (.wav) to perform multi-modal mental health assessment, detect sedentary fatigue, calculate burnout risk, and provide personalized coping interventions.

### Request

#### Method
```
POST /api/analyze
```

#### Headers
```
Content-Type: multipart/form-data
Authorization: Bearer <jwt_token>
```

#### Body Parameters (multipart/form-data)

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `text` | string (max 10,000 chars) | Yes | User's description of emotional state, context, concerns. Example: "I've been working 12 hours a day and feel mentally drained..." |
| `audio_file` | binary file (.wav, .mp3) | Yes | Audio recording of user's voice (10-120 seconds recommended). Used for vocal fatigue biomarker extraction. |
| `session_duration_minutes` | integer | No | How long the user has been sedentary (sitting) in minutes. Used to correlate with vocal fatigue. Default: 0 |
| `user_id` | string (UUID) | Yes | Unique user identifier for session history tracking. |
| `metadata` | JSON object | No | Additional context: `{"device": "mobile", "location": "home", "time_of_day": "evening"}` |

#### Example Request (cURL)
```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Authorization: Bearer eyJhbGci..." \
  -F "text=I feel exhausted and anxious about my workload" \
  -F "audio_file=@voice_sample.wav" \
  -F "session_duration_minutes=480" \
  -F "user_id=user_abc123"
```

#### Example Request (Python + requests)
```python
import requests

files = {
    'audio_file': open('voice_sample.wav', 'rb'),
}
data = {
    'text': 'I feel exhausted and anxious...',
    'session_duration_minutes': 480,
    'user_id': 'user_abc123',
}
headers = {'Authorization': f'Bearer {jwt_token}'}

response = requests.post(
    'http://localhost:8000/api/analyze',
    files=files,
    data=data,
    headers=headers
)
result = response.json()
```

---

### Response

#### HTTP Status Codes

| Code | Meaning |
|------|---------|
| `200` | Success – analysis completed |
| `400` | Bad Request – invalid input format |
| `401` | Unauthorized – missing/invalid JWT token |
| `413` | Payload Too Large – audio file > 50MB |
| `422` | Unprocessable Entity – validation error |
| `500` | Server Error – internal processing failure |

#### Success Response (200 OK)

```json
{
  "analysis_id": "analysis_20240326_143200_abc123",
  "timestamp": "2024-03-26T14:32:00.000Z",
  "emotional_insights": {
    "detected_emotion": "anxiety",
    "emotion_confidence": 0.92,
    "secondary_emotion": "sadness",
    "secondary_confidence": 0.41,
    "emotional_context": "Work-related stress with depressive ideation",
    "key_concerns": [
      "overwork/burnout",
      "social isolation felt",
      "lack of control"
    ]
  },
  
  "sedentary_fatigue_score": 78,
  "sedentary_fatigue_interpretation": "High fatigue indicators detected. Prolonged sitting (480 min) correlates with vocal degradation.",
  
  "vocal_biomarkers": {
    "pitch_mean_hz": 185.4,
    "pitch_stability": 0.34,
    "pitch_stability_interpretation": "Low stability indicates vocal strain (healthy: >0.65)",
    "vocal_energy_db": -18.2,
    "energy_decline_percent": 71,
    "energy_decline_interpretation": "Significant energy reduction suggests vocal/physical fatigue",
    "speech_rate_wpm": 125,
    "speech_rate_change_percent": -15,
    "pause_duration_seconds": 2.8,
    "pause_frequency": "elevated",
    "jitter_percent": 2.1,
    "shimmer_percent": 8.4
  },
  
  "burnout_risk": {
    "burnout_risk_percentage": 65,
    "risk_level": "yellow",
    "risk_factors": [
      {
        "factor": "sedentary_behavior",
        "weight": 25,
        "description": "480 minutes continuous sitting detected"
      },
      {
        "factor": "vocal_fatigue",
        "weight": 26,
        "description": "Pitch instability and reduced energy"
      },
      {
        "factor": "depression_indicators",
        "weight": 14,
        "description": "Text analysis reveals hopelessness, fatigue language"
      }
    ],
    "trajectory": "increasing",
    "days_until_critical": 3,
    "prediction_confidence": 0.87
  },
  
  "personalized_coping_exercise": {
    "exercise_id": "coping_breathing_001",
    "type": "breathing",
    "name": "4-7-8 Box Breathing",
    "duration_seconds": 300,
    "difficulty": "beginner",
    "instructions": [
      "Find a quiet, comfortable seated position.",
      "Inhale through your nose for 4 seconds.",
      "Hold the breath for 7 seconds.",
      "Exhale through your mouth for 8 seconds.",
      "Repeat 5-10 times.",
      "Note the calming effect on your nervous system."
    ],
    "expected_benefit": "Reduced anxiety, lower heart rate, improved focus",
    "best_time": "during work breaks or before sleep",
    "contraindications": "Avoid if experiencing panic attacks without professional guidance"
  },
  
  "alternative_exercises": [
    {
      "type": "movement",
      "name": "5-Minute Desk Stretch Routine",
      "duration_seconds": 300
    },
    {
      "type": "meditation",
      "name": "Body Scan Meditation",
      "duration_seconds": 600
    }
  ],
  
  "escalation": {
    "escalation_level": "yellow",
    "escalation_recommendation": "Consider scheduling with a mental health professional within 1 week",
    "action_items": [
      "Schedule therapy session",
      "Incorporate daily movement breaks (15 min/hour)",
      "Practice suggested breathing exercise twice daily"
    ],
    "crisis_indicators": false,
    "suicide_risk": false,
    "referral_resources": {
      "therapist_matching": "https://api.mentalhealth.app/therapist_match",
      "crisis_hotline": "988 (US Suicide & Crisis Lifeline)",
      "crisis_text_line": "Text HOME to 741741"
    }
  },
  
  "historical_analysis": {
    "total_sessions": 12,
    "last_analysis": "2024-03-25T10:15:00Z",
    "trend": "degrading",
    "session_frequency_improvement": "declining",
    "emotion_pattern": "anxiety increasing over past week",
    "recovery_rate": 0.42
  },
  
  "recommendations": [
    {
      "priority": "high",
      "recommendation": "Reduce sitting duration to max 4 hours without breaks",
      "reasoning": "Vocal fatigue + sedentary correlation indicates cumulative stress"
    },
    {
      "priority": "high",
      "recommendation": "Schedule mental health professional consultation",
      "reasoning": "Burnout risk at 65% with increasing trajectory"
    },
    {
      "priority": "medium",
      "recommendation": "Implement daily movement routine (yoga, walks)",
      "reasoning": "Combat sedentary behavior linked to mood deterioration"
    }
  ],
  
  "privacy_notice": "This analysis is encrypted and stored securely. Only you and authorized healthcare providers can access this data. See privacy policy for details.",
  "data_retention": "Stored for 2 years per HIPAA compliance"
}
```

#### Error Response (400 Bad Request)

```json
{
  "error": "Invalid request",
  "error_code": "INVALID_INPUT",
  "details": {
    "audio_file": "Audio file exceeds 50MB limit",
    "text": "Text field is required and cannot be empty"
  },
  "timestamp": "2024-03-26T14:32:00.000Z",
  "request_id": "req_abc123"
}
```

#### Error Response (401 Unauthorized)

```json
{
  "error": "Unauthorized",
  "error_code": "INVALID_TOKEN",
  "message": "JWT token expired or invalid",
  "timestamp": "2024-03-26T14:32:00.000Z"
}
```

---

### Response Field Descriptions

#### Emotional Insights
- **detected_emotion**: Primary emotion classification (joy, sadness, anger, anxiety, neutral, surprise, disgust, fear)
- **emotion_confidence**: Confidence score (0-1) of emotion detection
- **secondary_emotion**: Secondary detected emotion if relevant
- **emotional_context**: LLM-generated narrative interpretation of user's emotional state
- **key_concerns**: Extracted concerns/stressors from user text

#### Sedentary Fatigue Score
- **sedentary_fatigue_score**: 0-100 scale where >70 indicates high fatigue
- Calculated from vocal biomarkers + session duration correlation

#### Vocal Biomarkers (Technical Audio Features)
- **pitch_stability**: Measure of vocal consistency (0-1, higher = more stable)
- **energy_decline_percent**: % reduction in vocal energy vs baseline
- **speech_rate_change_percent**: % change in speaking speed
- **jitter/shimmer**: Measures of vocal instability (elevated = fatigue/strain)

#### Burnout Risk
- **burnout_risk_percentage**: 0-100% risk score
- **risk_level**: `green` (<30%), `yellow` (30-60%), `red` (>60%)
- **risk_factors**: Breakdown of contributing factors
- **trajectory**: `stable`, `increasing`, `decreasing`
- **days_until_critical**: Projected timeline to critical burnout state

#### Coping Exercise
- **type**: `breathing`, `movement`, `meditation`, `journaling`
- **instructions**: Step-by-step guided exercise
- **duration_seconds**: Time required
- **expected_benefit**: Documented benefits

#### Escalation
- **escalation_level**: `green` (self-care OK), `yellow` (professional recommended), `red` (emergency)
- **crisis_indicators**: Boolean flag for immediate intervention need
- **referral_resources**: Links to therapist matching, crisis hotlines

---

### Processing Pipeline

```
1. Audio Upload & Validation
   ↓
2. Audio Feature Extraction (librosa)
   ├─ Pitch analysis
   ├─ Energy analysis
   ├─ Spectral features
   └─ Speech rate estimation
   ↓
3. Vocal Fatigue Scoring (auralis_vfs or custom VFS)
   ↓
4. Text Processing & LLM Analysis (Gemini 1.5 Flash)
   ├─ Emotion classification
   ├─ Context extraction
   └─ Concern identification
   ↓
5. Correlation Analysis
   └─ Link vocal fatigue to sedentary duration
   ↓
6. Burnout Risk Model
   └─ Aggregate weighted risk factors
   ↓
7. Coping Exercise Generation
   └─ Select personalized exercise based on risk profile
   ↓
8. Escalation Logic
   └─ Determine appropriate intervention level
   ↓
9. Response Construction & Encryption
   ↓
10. Database Storage & History Update
```

---

### Rate Limiting

```
- Free tier: 5 requests per day
- Pro tier: 100 requests per day
- Enterprise: Unlimited
- Rate limit headers:
  X-RateLimit-Limit: 100
  X-RateLimit-Remaining: 87
  X-RateLimit-Reset: 1711449120
```

---

### Authentication

All authenticated endpoints require a valid JWT token:

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Token Acquisition** (POST /auth/login):
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Token Response**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

---

### Data Validation Rules

| Field | Rule |
|-------|------|
| `text` | Min 10 chars, Max 10,000 chars, no script tags |
| `audio_file` | Format: WAV/MP3, Size: < 50MB, Duration: 10-120 sec |
| `session_duration_minutes` | Integer, 0-1440, optional |
| `user_id` | UUID format, required |

---

### Performance Expectations

| Operation | Latency |
|-----------|---------|
| Audio upload | < 5 seconds |
| Feature extraction | 3-8 seconds |
| LLM analysis | 2-5 seconds |
| Risk calculation | < 1 second |
| **Total E2E** | **~10-20 seconds** |

---

### Example Implementation: Frontend JavaScript

```javascript
async function submitAnalysis(text, audioBlob, sessionMinutes, userId) {
  const formData = new FormData();
  formData.append('text', text);
  formData.append('audio_file', audioBlob, 'recording.wav');
  formData.append('session_duration_minutes', sessionMinutes);
  formData.append('user_id', userId);

  try {
    const response = await fetch('/api/analyze', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: formData
    });

    if (!response.ok) {
      const error = await response.json();
      console.error('Analysis failed:', error);
      return null;
    }

    const result = await response.json();
    
    // Display results
    displayEmotionalInsights(result.emotional_insights);
    displayFatigueScore(result.sedentary_fatigue_score);
    displayBurnoutRisk(result.burnout_risk);
    displayCopingExercise(result.personalized_coping_exercise);
    handleEscalation(result.escalation);
    
    return result;
  } catch (error) {
    console.error('Request failed:', error);
  }
}
```

---

### Compliance & Security

- **Encryption**: TLS 1.3 in transit, AES-256 at rest
- **HIPAA**: Compliant with PHI storage and transmission requirements
- **GDPR**: User data retention, right to deletion implemented
- **PCI-DSS**: If payment processing integrated
- **Audit Logging**: All access logged with timestamps and user IDs

---

### Additional Endpoints (Planned)

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/dashboard` | GET | Retrieve user's historical analysis and trends |
| `/coping-exercise/{exercise_id}` | GET | Get detailed exercise instructions |
| `/escalate` | POST | Manually trigger professional escalation |
| `/therapist-match` | POST | Find recommended therapists |
| `/user/profile` | GET/PUT | Manage user profile and preferences |
| `/history` | GET | Retrieve past analyses |

---

**Last Updated**: March 2024  
**Maintained By**: Development Team
