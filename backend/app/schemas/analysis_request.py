"""
Pydantic schemas for API request/response validation
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime


# ============================================
# POST /analyze - Request Schema
# ============================================

class AnalyzeRequest(BaseModel):
    """Request body for /analyze endpoint"""
    text: str = Field(..., min_length=10, max_length=10000, description="User's emotional description")
    session_duration_minutes: int = Field(default=0, ge=0, le=1440, description="Minutes of continuous sitting")
    user_id: str = Field(..., description="Unique user identifier (UUID)")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="Additional context")

    class Config:
        schema_extra = {
            "example": {
                "text": "I've been working 12 hours and feeling mentally exhausted with anxiety",
                "session_duration_minutes": 480,
                "user_id": "user_abc123",
                "metadata": {"device": "mobile", "location": "home"}
            }
        }


# ============================================
# POST /analyze - Response Schema
# ============================================

class EmotionalInsights(BaseModel):
    """Emotional analysis results from Gemini LLM"""
    detected_emotion: str = Field(..., description="Primary emotion (joy, sadness, anger, anxiety, etc.)")
    emotion_confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score (0-1)")
    secondary_emotion: Optional[str] = None
    secondary_confidence: Optional[float] = None
    emotional_context: str = Field(..., description="LLM narrative interpretation")
    key_concerns: List[str] = Field(default_factory=list, description="Extracted concerns/stressors")


class VocalBiomarkers(BaseModel):
    """Audio-extracted vocal fatigue indicators"""
    pitch_mean_hz: float
    pitch_stability: float = Field(..., ge=0.0, le=1.0, description="Stability (>0.65 = healthy)")
    pitch_stability_interpretation: str
    vocal_energy_db: float
    energy_decline_percent: float = Field(..., ge=0.0, le=100.0)
    energy_decline_interpretation: str
    speech_rate_wpm: float
    speech_rate_change_percent: float
    pause_duration_seconds: float
    pause_frequency: str
    jitter_percent: float
    shimmer_percent: float


class RiskFactor(BaseModel):
    """Individual risk contribution"""
    factor: str
    weight: float = Field(..., ge=0.0, le=100.0, description="Weight in risk calculation")
    description: str


class BurnoutRisk(BaseModel):
    """Burnout risk assessment"""
    burnout_risk_percentage: float = Field(..., ge=0.0, le=100.0)
    risk_level: str = Field(..., description="green (<30%), yellow (30-60%), red (>60%)")
    risk_factors: List[RiskFactor]
    trajectory: str = Field(..., description="stable, increasing, or decreasing")
    days_until_critical: Optional[int] = None
    prediction_confidence: float


class CopingExercise(BaseModel):
    """Personalized coping intervention"""
    exercise_id: str
    type: str = Field(..., description="breathing, movement, meditation, journaling")
    name: str
    duration_seconds: int
    difficulty: str
    instructions: List[str]
    expected_benefit: str
    best_time: str
    contraindications: Optional[str] = None


class EscalationResources(BaseModel):
    """Professional resources for escalation"""
    therapist_matching: Optional[str] = None
    crisis_hotline: Optional[str] = None
    crisis_text_line: Optional[str] = None
    emergency_services: Optional[str] = None


class Escalation(BaseModel):
    """Escalation routing"""
    escalation_level: str = Field(..., description="green, yellow, or red")
    escalation_recommendation: str
    action_items: List[str]
    crisis_indicators: bool
    suicide_risk: bool
    referral_resources: EscalationResources


class HistoricalAnalysis(BaseModel):
    """User's historical trends"""
    total_sessions: int
    last_analysis: Optional[datetime] = None
    trend: str
    session_frequency_improvement: str
    emotion_pattern: str
    recovery_rate: float


class Recommendation(BaseModel):
    """Individual recommendation"""
    priority: str = Field(..., description="high, medium, low")
    recommendation: str
    reasoning: str


class AnalyzeResponse(BaseModel):
    """Response from /analyze endpoint"""
    analysis_id: str
    timestamp: datetime
    emotional_insights: EmotionalInsights
    sedentary_fatigue_score: float = Field(..., ge=0.0, le=100.0)
    sedentary_fatigue_interpretation: str
    vocal_biomarkers: VocalBiomarkers
    burnout_risk: BurnoutRisk
    personalized_coping_exercise: CopingExercise
    alternative_exercises: List[CopingExercise] = Field(default_factory=list)
    escalation: Escalation
    historical_analysis: Optional[HistoricalAnalysis] = None
    recommendations: List[Recommendation]
    privacy_notice: str = Field(default="Data encrypted and stored securely per HIPAA")
    data_retention: str = Field(default="Stored for 2 years per HIPAA compliance")

    class Config:
        schema_extra = {
            "example": {
                "analysis_id": "analysis_20240326_143200_abc123",
                "timestamp": "2024-03-26T14:32:00.000Z",
                "emotional_insights": {
                    "detected_emotion": "anxiety",
                    "emotion_confidence": 0.92,
                    "emotional_context": "Work-related stress indicator"
                },
                "sedentary_fatigue_score": 78,
                "burnout_risk": {"burnout_risk_percentage": 65, "risk_level": "yellow"}
            }
        }


# ============================================
# Error Response Schema
# ============================================

class ErrorDetail(BaseModel):
    """Individual error detail"""
    field: str
    message: str


class ErrorResponse(BaseModel):
    """Standard error response"""
    error: str
    error_code: str
    details: Optional[Dict[str, str]] = None
    timestamp: datetime
    request_id: Optional[str] = None
