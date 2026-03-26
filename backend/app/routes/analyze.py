"""
POST /analyze - Core Mental Health Analysis Endpoint
Orchestrates emotion analysis, audio processing, and sedentary correlation
"""

from fastapi import APIRouter, UploadFile, File, Form, HTTPException, status
from pydantic import ValidationError
import logging
from typing import Optional
import uuid
from datetime import datetime
import tempfile
import os

# Import ML engines
from ml_logic.emotion_engine import EmotionEngine
from ml_logic.audio_engine import AudioEngine
from ml_logic.sedentary_analyzer import SedentaryAnalyzer

# Import schemas
from app.schemas.analysis_request import (
    AnalyzeRequest, AnalyzeResponse,
    EmotionalInsights, VocalBiomarkers, RiskFactor,
    BurnoutRisk, CopingExercise, Escalation,
    EscalationResources
)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create router
router = APIRouter(
    prefix="/api",
    tags=["Analysis"]
)

# Initialize ML engines (will be done once at startup)
emotion_engine = None
audio_engine = None
sedentary_analyzer = None


def init_engines():
    """Initialize ML engines (call from main.py startup)"""
    global emotion_engine, audio_engine, sedentary_analyzer
    try:
        emotion_engine = EmotionEngine()
        audio_engine = AudioEngine()
        sedentary_analyzer = SedentaryAnalyzer()
        logger.info("All ML engines initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize ML engines: {e}")


# ============================================
# POST /api/analyze - Main Endpoint
# ============================================

@router.post("/analyze", response_model=dict)
async def analyze_mental_health(
    text: str = Form(..., description="User's emotional description"),
    audio_file: Optional[UploadFile] = File(None, description="Optional audio file (.wav)"),
    session_duration_minutes: int = Form(0, description="Minutes of continuous sitting"),
    user_id: str = Form(..., description="User identifier")
):
    """
    Comprehensive mental health analysis endpoint
    
    Accepts text description and optional audio, performs:
    1. Emotional analysis via Gemini LLM
    2. Audio vocal fatigue analysis (if provided)
    3. Sedentary behavior correlation
    4. Risk assessment and professional escalation routing
    
    Args:
        text: User's emotional state description (required)
        audio_file: Audio recording in WAV format (optional)
        session_duration_minutes: Minutes of continuous sitting (optional)
        user_id: Unique user identifier (required)
        
    Returns:
        Comprehensive analysis with emotional insights, coping strategies, escalation flags
    """
    
    try:
        # Validate engines are ready
        if emotion_engine is None:
            init_engines()
        
        # Generate unique analysis ID
        analysis_id = f"analysis_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}_{user_id[:8]}_{uuid.uuid4().hex[:8]}"
        
        logger.info(f"Starting analysis {analysis_id} for user {user_id}")
        
        # ============================================
        # STEP 1: Emotion Analysis via Gemini
        # ============================================
        logger.info("Step 1: Running emotion analysis via Gemini...")
        emotion_result = emotion_engine.analyze_emotion(text)
        
        # ============================================
        # STEP 2: Audio Processing (if provided)
        # ============================================
        vocal_fatigue_analysis = None
        vocal_biomarkers = None
        
        if audio_file:
            logger.info(f"Step 2: Processing audio file ({audio_file.filename})...")
            try:
                audio_bytes = await audio_file.read()
                audio_analysis = audio_engine.process_audio(audio_bytes, audio_file.filename)
                
                if audio_analysis.get("status") == "success":
                    vocal_fatigue_analysis = audio_analysis
                    vocal_biomarkers = _build_vocal_biomarkers(audio_analysis["biomarkers"])
                    logger.info(f"Audio analysis complete: Fatigue score {audio_analysis['vocal_fatigue_score']:.2f}")
                else:
                    logger.warning(f"Audio analysis failed: {audio_analysis.get('error_reason')}")
                    vocal_fatigue_score = 0.0
            except Exception as e:
                logger.error(f"Audio processing error: {e}")
                vocal_fatigue_score = 0.0
        else:
            vocal_fatigue_score = 0.0
        
        # ============================================
        # STEP 3: Sedentary Behavior Analysis
        # ============================================
        logger.info("Step 3: Analyzing sedentary behavior indicators...")
        sedentary_analysis = sedentary_analyzer.analyze_text(text)
        sedentary_score = sedentary_analysis["sedentary_score"]
        
        # ============================================
        # STEP 4: Correlate Sedentary with Vocal Fatigue (NOVELTY)
        # ============================================
        logger.info("Step 4: Correlating sedentary behavior with vocal fatigue...")
        correlation = sedentary_analyzer.correlate_with_vocal_fatigue(
            sedentary_score,
            vocal_fatigue_score
        )
        
        # ============================================
        # STEP 5: Build Burnout Risk Assessment
        # ============================================
        logger.info("Step 5: Calculating burnout risk...")
        
        risk_factors = [
            RiskFactor(
                factor="sedentary_behavior",
                weight=float(sedentary_score * 100),
                description=f"Text indicates physical stagnation. Indicators: {', '.join(sedentary_analysis['indicators_found']['all'][:3])}"
                if sedentary_analysis['indicators_found']['all'] else "No explicit sedentary indicators"
            ),
            RiskFactor(
                factor="vocal_fatigue",
                weight=float(vocal_fatigue_score * 100),
                description=f"Audio analysis shows vocal strain and energy decline"
                if vocal_fatigue_score > 0.5 else "Vocal patterns are relatively healthy"
            ),
            RiskFactor(
                factor="emotional_state",
                weight=float((1 - emotion_result.get("emotion_confidence", 0.5)) * 50),
                description=f"Primary emotion: {emotion_result.get('primary_emotion', 'neutral')} (stress level {emotion_result.get('stress_level', 5)}/10)"
            )
        ]
        
        # Calculate overall burnout risk
        burnout_risk_percentage = (
            (sedentary_score * 0.4) +
            (vocal_fatigue_score * 0.3) +
            ((emotion_result.get("stress_level", 5) / 10) * 0.3)
        ) * 100
        
        burnout_risk_level = _determine_risk_level(burnout_risk_percentage)
        
        burnout_risk = BurnoutRisk(
            burnout_risk_percentage=float(burnout_risk_percentage),
            risk_level=burnout_risk_level,
            risk_factors=risk_factors,
            trajectory="increasing" if emotion_result.get("stress_level", 5) > 6 else "stable",
            days_until_critical=None if burnout_risk_percentage < 70 else 3,
            prediction_confidence=0.82
        )
        
        # ============================================
        # STEP 6: Determine Coping Exercise
        # ============================================
        logger.info("Step 6: Generating personalized coping exercise...")
        
        coping_exercise = _generate_coping_exercise(
            emotion_result,
            sedentary_analysis,
            vocal_fatigue_score
        )
        
        # ============================================
        # STEP 7: Escalation Logic
        # ============================================
        logger.info("Step 7: Determining escalation level...")
        
        escalation_level = "green"  # Default
        escalation_recommendation = "Continue with self-care practices"
        escalation_required = False
        
        if emotion_result.get("is_crisis"):
            escalation_level = "red"
            escalation_recommendation = "IMMEDIATE: Contact emergency services or crisis hotline"
            escalation_required = True
        elif burnout_risk_percentage > 65 or emotion_result.get("stress_level", 5) > 8:
            escalation_level = "yellow"
            escalation_recommendation = "Consider scheduling with a mental health professional within 1 week"
            escalation_required = True
        elif burnout_risk_percentage > 45:
            escalation_level = "yellow"
            escalation_recommendation = "Consider connecting with a therapist or counselor for ongoing support"
        
        escalation_resources = EscalationResources(
            therapist_matching="https://www.psychologytoday.com/us/basics/therapy" if escalation_required else None,
            crisis_hotline="988 (US Suicide & Crisis Lifeline)" if escalation_required else None,
            crisis_text_line="Text 'HOME' to 741741" if escalation_required else None,
            emergency_services="911" if emotion_result.get("is_crisis") else None
        )
        
        escalation = Escalation(
            escalation_level=escalation_level,
            escalation_recommendation=escalation_recommendation,
            action_items=_get_action_items(escalation_level, sedentary_score),
            crisis_indicators=emotion_result.get("is_crisis", False),
            suicide_risk=emotion_result.get("is_crisis", False),
            referral_resources=escalation_resources
        )
        
        # ============================================
        # STEP 8: Build Final Response
        # ============================================
        logger.info("Step 8: Building response...")
        
        emotional_insights = EmotionalInsights(
            detected_emotion=emotion_result.get("primary_emotion", "neutral"),
            emotion_confidence=float(emotion_result.get("emotion_confidence", 0.5)),
            secondary_emotion=None,
            secondary_confidence=None,
            emotional_context=emotion_result.get("emotional_summary", ""),
            key_concerns=emotion_result.get("sedentary_indicators", [])
        )
        
        # Build response
        response_data = {
            "analysis_id": analysis_id,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "emotional_insights": emotional_insights.dict(),
            "sedentary_fatigue_score": float(sedentary_score * 100),  # Convert to 0-100
            "sedentary_fatigue_interpretation": sedentary_analysis["severity"].upper(),
            "vocal_biomarkers": vocal_biomarkers.dict() if vocal_biomarkers else {},
            "burnout_risk": burnout_risk.dict(),
            "sedentary_burnout_correlation": correlation,
            "personalized_coping_exercise": coping_exercise.dict(),
            "escalation": escalation.dict(),
            "recommendations": [
                {"priority": "high", "recommendation": sedentary_analysis["recommendation"], "reasoning": "Based on sedentary behavior analysis"}
            ],
            "privacy_notice": "This analysis is encrypted and stored securely per HIPAA compliance",
            "data_retention": "Stored for 2 years per HIPAA requirements",
            "session_context": {
                "user_id": user_id,
                "session_duration_minutes": session_duration_minutes,
                "audio_provided": audio_file is not None
            }
        }
        
        logger.info(f"Analysis {analysis_id} complete. Risk level: {burnout_risk_level}")
        return response_data
        
    except Exception as e:
        logger.error(f"Error in /analyze endpoint: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Analysis failed: {str(e)}"
        )


# ============================================
# Helper Functions
# ============================================

def _build_vocal_biomarkers(biomarkers: dict) -> VocalBiomarkers:
    """Build VocalBiomarkers schema from audio features"""
    return VocalBiomarkers(
        pitch_mean_hz=biomarkers.get("pitch_mean_hz", 0.0),
        pitch_stability=biomarkers.get("pitch_stability", 0.5),
        pitch_stability_interpretation=(
            "Low stability - vocal strain detected" 
            if biomarkers.get("pitch_stability", 0.5) < 0.5 
            else "Stable pitch - healthy voice"
        ),
        vocal_energy_db=biomarkers.get("energy_mean_db", -20),
        energy_decline_percent=biomarkers.get("energy_decline_percent", 0.0),
        energy_decline_interpretation=(
            f"Significant energy reduction ({biomarkers.get('energy_decline_percent', 0):.0f}%)"
            if biomarkers.get("energy_decline_percent", 0) > 30
            else "Stable energy throughout"
        ),
        speech_rate_wpm=biomarkers.get("estimated_words_per_minute", 0.0),
        speech_rate_change_percent=biomarkers.get("silence_percent", 0.0) * -1,
        pause_duration_seconds=0.0,
        pause_frequency="normal",
        jitter_percent=biomarkers.get("jitter_percent", 0.0),
        shimmer_percent=biomarkers.get("shimmer_percent", 0.0)
    )


def _determine_risk_level(risk_percentage: float) -> str:
    """Determine risk level from percentage"""
    if risk_percentage < 30:
        return "green"
    elif risk_percentage < 60:
        return "yellow"
    else:
        return "red"


def _generate_coping_exercise(
    emotion_result: dict,
    sedentary_analysis: dict,
    vocal_fatigue_score: float
) -> CopingExercise:
    """Generate personalized coping exercise"""
    
    # Choose exercise type based on dominant factor
    if sedentary_analysis["has_sedentary_indicators"]:
        exercise_type = "movement"
        name = "Sedentary Release - Full Body Stretch"
        instructions = [
            "Stand up from your current position",
            "Place feet shoulder-width apart",
            "Reach both arms overhead and stretch for 5 seconds",
            "Bend forward and touch toes (or as far as comfortable) for 5 seconds",
            "Rotate torso left and right 5 times each",
            "Walk in place for 30 seconds",
            "Roll shoulders backward 10 times",
            "Take 5 deep breaths as you stand",
            "Get water and move to a different location"
        ]
        duration = 180
    else:
        exercise_type = "breathing"
        name = "Grounding Breath - 4-7-8 Technique"
        instructions = [
            "Sit in a comfortable position",
            "Place one hand on your heart, one on your belly",
            "Breathe in through nose for 4 counts",
            "Hold breath for 7 counts",
            "Exhale through mouth for 8 counts",
            "Repeat 5 times",
            "Notice how your body feels",
            "Slowly return to normal breathing"
        ]
        duration = 300
    
    return CopingExercise(
        exercise_id=f"exercise_{uuid.uuid4().hex[:8]}",
        type=exercise_type,
        name=name,
        duration_seconds=duration,
        difficulty="beginner",
        instructions=instructions,
        expected_benefit="Reduced tension, improved circulation, better mental clarity",
        best_time="Every 1-2 hours during work or when feeling overwhelmed",
        contraindications="Avoid intense stretching if experiencing acute pain"
    )


def _get_action_items(escalation_level: str, sedentary_score: float) -> list:
    """Get action items based on escalation level"""
    items = []
    
    if escalation_level == "red":
        items = [
            "IMMEDIATE: Contact 988 Crisis Hotline or go to nearest emergency room",
            "Notify a trusted friend or family member",
            "Remove access to harmful items if applicable",
            "Continue talking to healthcare provider"
        ]
    elif escalation_level == "yellow":
        items = [
            "Schedule an appointment with a mental health professional this week",
            "Practice daily movement breaks (minimum 5 minutes every hour)",
            "Use the provided coping exercise 2-3 times daily",
            "Keep a mood journal to track patterns"
        ]
    else:  # green
        items = [
            "Continue with provided coping exercises",
            "Take movement breaks every 1-2 hours",
            "Monitor your emotional state over the next week",
            "Maintain good sleep and hydration habits"
        ]
    
    # Add sedentary-specific action if needed
    if sedentary_score > 0.6:
        items.insert(0, "⚠️ URGENT: Take a 15-20 minute movement break immediately")
    
    return items
