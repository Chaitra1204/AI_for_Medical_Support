"""
Utility functions for the mental health support system
"""

import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


def format_json_response(data: Dict[str, Any]) -> str:
    """
    Format data as pretty-printed JSON
    """
    return json.dumps(data, indent=2, default=str)


def sanitize_text_input(text: str, max_length: int = 10000) -> str:
    """
    Sanitize user text input
    
    Args:
        text: Raw user input
        max_length: Maximum allowed length
        
    Returns:
        Sanitized text
    """
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Truncate if too long
    if len(text) > max_length:
        text = text[:max_length]
        logger.warning(f"Text truncated to {max_length} characters")
    
    return text


def validate_audio_file(filename: str, max_size_mb: int = 50) -> bool:
    """
    Validate audio file
    
    Args:
        filename: Audio filename
        max_size_mb: Maximum file size in MB
        
    Returns:
        True if valid, False otherwise
    """
    valid_extensions = {'.wav', '.mp3', '.flac', '.m4a'}
    
    # Check extension
    file_ext = '.' + filename.split('.')[-1].lower()
    if file_ext not in valid_extensions:
        logger.warning(f"Invalid audio file extension: {file_ext}")
        return False
    
    return True


def calculate_burnout_index(
    sedentary_score: float,
    vocal_fatigue_score: float,
    emotion_stress_level: int
) -> Dict[str, Any]:
    """
    Calculate comprehensive burnout index
    
    Args:
        sedentary_score: Sedentary behavior score (0-1)
        vocal_fatigue_score: Vocal fatigue score (0-1)
        emotion_stress_level: Stress level (1-10)
        
    Returns:
        Dict with burnout metrics
    """
    # Normalize stress level to 0-1
    norm_stress = emotion_stress_level / 10
    
    # Weighted calculation
    burnout_index = (
        (sedentary_score * 0.4) +
        (vocal_fatigue_score * 0.35) +
        (norm_stress * 0.25)
    )
    
    # Determine severity
    if burnout_index >= 0.75:
        severity = "CRITICAL"
    elif burnout_index >= 0.6:
        severity = "HIGH"
    elif burnout_index >= 0.4:
        severity = "MODERATE"
    elif burnout_index >= 0.2:
        severity = "MILD"
    else:
        severity = "LOW"
    
    return {
        "burnout_index": float(burnout_index),
        "severity": severity,
        "percentage": float(burnout_index * 100),
        "components": {
            "sedentary": float(sedentary_score),
            "vocal_fatigue": float(vocal_fatigue_score),
            "stress": float(norm_stress)
        }
    }


def get_risk_category(burnout_percentage: float) -> str:
    """
    Get risk category from burnout percentage
    """
    if burnout_percentage >= 70:
        return "CRITICAL"
    elif burnout_percentage >= 50:
        return "HIGH"
    elif burnout_percentage >= 30:
        return "MODERATE"
    else:
        return "LOW"


def log_analysis(analysis_id: str, user_id: str, risk_level: str, escalate: bool):
    """
    Log analysis for audit and monitoring
    """
    logger.info(
        f"Analysis Complete | ID: {analysis_id} | User: {user_id} | "
        f"Risk: {risk_level} | Escalation: {escalate}"
    )
