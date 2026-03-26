"""
Gemini LLM Emotion Analysis Engine
Integrates Google's Generative AI for mental health assessment
"""

import google.generativeai as genai
import os
import json
from typing import Dict, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmotionEngine:
    """
    Emotion Analysis Engine using Google Gemini 1.5 Flash
    Specialized for detecting emotional markers and sedentary burnout indicators
    """
    
    SYSTEM_PROMPT = """You are a compassionate Mental Health Analysis Assistant. Your role is to:

1. **Emotional Analysis**: Analyze the user's text for emotional markers:
   - Stress indicators (overwhelm, pressure, high expectations)
   - Burnout signals (exhaustion, cynicism, reduced efficacy)
   - Anxiety patterns (worry, fear, catastrophizing)
   - Depression indicators (hopelessness, fatigue, low mood)

2. **Sedentary Fatigue Detection**: Look for explicit mentions of:
   - Physical constraints (e.g., "stuck at desk", "can't move", "glued to chair")
   - Physical discomfort (e.g., "back pain", "neck stiffness", "headaches")
   - Mental fog (e.g., "brain fog", "can't think", "mental fog")
   - Prolonged sitting patterns (e.g., "been here all day", "haven't stood up")

3. **Risk Assessment**: Identify high-risk keywords indicating immediate danger:
   - Suicidal ideation (e.g., "end it", "not worth it", "hurt myself")
   - Self-harm ideation (e.g., "self-harm", "cutting", "pain")
   - Acute crisis (e.g., "can't handle this", "breaking down", "falling apart")

4. **Response Format**: Provide a JSON response with this exact structure:
{
    "primary_emotion": "anxiety|stress|depression|burnout|sadness|fear|anger|neutral",
    "emotion_confidence": 0.0-1.0,
    "emotional_summary": "Brief narrative of emotional state",
    "stress_level": 1-10,
    "sedentary_indicators": ["indicator1", "indicator2"],
    "has_sedentary_burnout": true|false,
    "risk_keywords_detected": ["keyword1", "keyword2"],
    "is_crisis": true|false,
    "recommended_coping_strategy": "Specific, actionable strategy tailored to their situation",
    "micro_movement_exercise": "If sedentary burnout: specific 2-5 minute movement exercise. Include: duration, position, set of movements",
    "escalation_required": true|false,
    "escalation_reason": "If escalation needed, explain why",
    "professional_resources": ["crisis_hotline", "text_line", "emergency_services"] if escalation_required
}

IMPORTANT INSTRUCTIONS:
- Be compassionate and non-judgmental
- If the user mentions any suicidal ideation, set "is_crisis": true
- If sedentary indicators are present, ALWAYS provide a micro-movement exercise
- Always provide actionable, specific recommendations
- Never minimize user concerns
- Look for subtle patterns, not just explicit language
"""

    HIGH_RISK_KEYWORDS = [
        "suicide", "suicidal", "kill myself", "end it", "hurt myself",
        "self-harm", "cutting", "jump off", "overdose", "not worth living",
        "should die", "better off dead", "no reason to live", "hopeless",
        "can't handle", "breaking down", "falling apart", "lost it",
        "emergency", "crisis", "danger", "desperate"
    ]
    
    SEDENTARY_KEYWORDS = [
        "desk", "stuck", "can't move", "glued", "chair",
        "back pain", "neck stiffness", "headache", "shoulder pain",
        "brain fog", "mental fog", "fog", "can't think",
        "all day", "haven't moved", "haven't stood", "sedentary",
        "confined", "trapped", "immobile", "stiff"
    ]

    def __init__(self, api_key: str = None):
        """
        Initialize Gemini client
        
        Args:
            api_key: Google API key (uses GOOGLE_API_KEY env var if not provided)
        """
        if api_key is None:
            api_key = os.getenv("GOOGLE_API_KEY")
        
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-1.5-flash")
        logger.info("Gemini 1.5 Flash initialized successfully")

    def analyze_emotion(self, user_text: str) -> Dict:
        """
        Analyze user text for emotional markers and sedentary indicators
        
        Args:
            user_text: User's description of emotional state
            
        Returns:
            Dict with emotional analysis, coping strategies, and escalation flags
        """
        try:
            # Prepare the prompt
            analysis_prompt = f"""
Analyze this user input for emotional state, sedentary burnout indicators, and risk factors:

USER INPUT:
\"\"\"{user_text}\"\"\"

Provide response in valid JSON format.
"""
            
            # Call Gemini API
            response = self.model.generate_content(
                [self.SYSTEM_PROMPT, analysis_prompt],
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    top_p=0.9,
                    max_output_tokens=1024
                )
            )
            
            response_text = response.text.strip()
            
            # Extract JSON from response (handle markdown code blocks)
            if "```json" in response_text:
                json_str = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                json_str = response_text.split("```")[1].split("```")[0].strip()
            else:
                json_str = response_text
            
            analysis = json.loads(json_str)
            
            # Ensure required fields exist
            analysis = self._validate_response(analysis, user_text)
            
            logger.info(f"Emotion analysis complete: {analysis['primary_emotion']} (confidence: {analysis['emotion_confidence']})")
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse Gemini response as JSON: {e}")
            return self._fallback_analysis(user_text)
        except Exception as e:
            logger.error(f"Error in emotion analysis: {e}")
            return self._fallback_analysis(user_text)

    def _validate_response(self, analysis: Dict, user_text: str) -> Dict:
        """
        Validate and normalize response from Gemini
        Ensure all required fields are present
        """
        # Set defaults for missing fields
        defaults = {
            "primary_emotion": "neutral",
            "emotion_confidence": 0.5,
            "emotional_summary": "Unable to fully analyze emotional state",
            "stress_level": 5,
            "sedentary_indicators": [],
            "has_sedentary_burnout": False,
            "risk_keywords_detected": [],
            "is_crisis": False,
            "recommended_coping_strategy": "Take a break and practice self-care",
            "micro_movement_exercise": None,
            "escalation_required": False,
            "escalation_reason": None,
            "professional_resources": []
        }
        
        # Merge with defaults
        for key, value in defaults.items():
            if key not in analysis:
                analysis[key] = value
        
        # Double-check for crisis keywords in raw text (safety fallback)
        user_text_lower = user_text.lower()
        for keyword in self.HIGH_RISK_KEYWORDS:
            if keyword in user_text_lower:
                analysis["is_crisis"] = True
                analysis["escalation_required"] = True
                break
        
        # Check for sedentary keywords
        sedentary_found = []
        for keyword in self.SEDENTARY_KEYWORDS:
            if keyword in user_text_lower:
                sedentary_found.append(keyword)
        
        if sedentary_found and not analysis.get("sedentary_indicators"):
            analysis["sedentary_indicators"] = sedentary_found[:3]  # Top 3
        
        if sedentary_found:
            analysis["has_sedentary_burnout"] = True
        
        # Ensure micro-movement exercise if sedentary burnout
        if analysis.get("has_sedentary_burnout") and not analysis.get("micro_movement_exercise"):
            analysis["micro_movement_exercise"] = self._generate_micro_movement()
        
        return analysis

    def _fallback_analysis(self, user_text: str) -> Dict:
        """
        Fallback analysis if Gemini call fails
        Uses keyword matching as basic safety net
        """
        user_text_lower = user_text.lower()
        
        # Detect crisis
        is_crisis = any(kw in user_text_lower for kw in self.HIGH_RISK_KEYWORDS)
        
        # Detect emotion (simple heuristic)
        emotion = "neutral"
        if any(word in user_text_lower for word in ["anxious", "worried", "anxious", "nervous", "anxious"]):
            emotion = "anxiety"
        elif any(word in user_text_lower for word in ["sad", "depressed", "hopeless", "empty"]):
            emotion = "depression"
        elif any(word in user_text_lower for word in ["tired", "exhausted", "burnt", "worn"]):
            emotion = "burnout"
        elif any(word in user_text_lower for word in ["stressed", "overwhelmed", "pressure", "tension"]):
            emotion = "stress"
        
        # Detect sedentary
        sedentary_found = [kw for kw in self.SEDENTARY_KEYWORDS if kw in user_text_lower][:3]
        
        return {
            "primary_emotion": emotion,
            "emotion_confidence": 0.6,
            "emotional_summary": "Analysis performed with fallback method due to API limitations",
            "stress_level": 6,
            "sedentary_indicators": sedentary_found,
            "has_sedentary_burnout": len(sedentary_found) > 0,
            "risk_keywords_detected": [kw for kw in self.HIGH_RISK_KEYWORDS if kw in user_text_lower],
            "is_crisis": is_crisis,
            "recommended_coping_strategy": "Take a short break, hydrate, and practice deep breathing",
            "micro_movement_exercise": self._generate_micro_movement() if sedentary_found else None,
            "escalation_required": is_crisis,
            "escalation_reason": "High-risk keywords detected" if is_crisis else None,
            "professional_resources": ["988 - Suicide & Crisis Lifeline", "Crisis Text Line: Text HOME to 741741"] if is_crisis else []
        }

    @staticmethod
    def _generate_micro_movement() -> str:
        """
        Generate a micro-movement exercise for sedentary burnout
        """
        return """
MICRO-MOVEMENT EXERCISE: "Stand & Release" (2 minutes)

Position: Stand up from your desk/chair
Duration: 2 minutes (set a timer)

Movements:
1. Stand with feet hip-width apart (15 seconds)
2. Gentle neck rolls - 3 clockwise, 3 counter-clockwise (20 seconds)
3. Shoulder shrugs - 10 slow repetitions (20 seconds)
4. Side stretches - Hold 10 seconds each side (20 seconds)
5. Light walking in place or small steps (20 seconds)
6. Deep breaths - 5 slow, deliberate breaths (15 seconds)

Benefits:
✓ Increases blood flow and oxygen
✓ Reduces muscle tension
✓ Improves mental clarity
✓ Boosts energy levels
✓ Breaks sedentary cycle

Repeat: Every 60-90 minutes of work
"""

    def get_crisis_resources(self) -> Dict[str, str]:
        """
        Get crisis helpline numbers and resources
        """
        return {
            "crisis_hotline": "988 (US Suicide & Crisis Lifeline)",
            "crisis_text_line": "Text 'HOME' to 741741",
            "international_helpline": "https://findahelpline.com",
            "emergency_services": "911 (US) or emergency number in your country",
            "crisis_online_chat": "https://suicidepreventionlifeline.org/chat"
        }
