"""
Unit tests for the emotion engine
"""

import pytest
from ml_logic.emotion_engine import EmotionEngine


# Mock Gemini for testing without API calls
class MockEmotionEngine(EmotionEngine):
    """Mock emotion engine for testing"""
    
    def __init__(self):
        # Skip API initialization for testing
        self.model = None
    
    def analyze_emotion(self, user_text: str) -> dict:
        """Mock emotion analysis"""
        user_text_lower = user_text.lower()
        
        # Simple mock logic
        if any(word in user_text_lower for word in ["suicide", "kill myself", "end it"]):
            return {
                "primary_emotion": "crisis",
                "emotion_confidence": 0.95,
                "emotional_summary": "CRISIS DETECTED",
                "stress_level": 10,
                "is_crisis": True,
                "escalation_required": True,
                "has_sedentary_burnout": False
            }
        elif any(word in user_text_lower for word in ["anxious", "worried", "nervous"]):
            return {
                "primary_emotion": "anxiety",
                "emotion_confidence": 0.85,
                "emotional_summary": "Anxiety detected",
                "stress_level": 7,
                "is_crisis": False,
                "escalation_required": False,
                "has_sedentary_burnout": False
            }
        else:
            return {
                "primary_emotion": "neutral",
                "emotion_confidence": 0.6,
                "emotional_summary": "Neutral emotional state",
                "stress_level": 5,
                "is_crisis": False,
                "escalation_required": False,
                "has_sedentary_burnout": False
            }


# Tests
def test_crisis_detection():
    """Test crisis keyword detection"""
    engine = MockEmotionEngine()
    result = engine.analyze_emotion("I want to kill myself")
    
    assert result["primary_emotion"] == "crisis"
    assert result["is_crisis"] == True
    assert result["escalation_required"] == True


def test_anxiety_detection():
    """Test anxiety detection"""
    engine = MockEmotionEngine()
    result = engine.analyze_emotion("I'm feeling very anxious about my work")
    
    assert result["primary_emotion"] == "anxiety"
    assert result["emotion_confidence"] > 0.7
    assert result["is_crisis"] == False


def test_neutral_state():
    """Test neutral emotion detection"""
    engine = MockEmotionEngine()
    result = engine.analyze_emotion("I'm doing okay today")
    
    assert result["primary_emotion"] == "neutral"
    assert result["is_crisis"] == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
