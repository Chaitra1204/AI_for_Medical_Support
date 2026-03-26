"""
Sedentary Behavior & Burnout Analyzer
Text-based detection of physical stagnation markers
"""

import logging
from typing import Dict, List, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SedentaryAnalyzer:
    """
    Detect and correlate sedentary behavior with vocal fatigue and emotional state
    This is the core novelty feature of the system
    """
    
    # Physical stagnation indicators
    SEDENTARY_KEYWORDS = {
        "desk_work": ["desk", "office", "office chair", "workspace", "workstation", "computer"],
        "immobility": ["stuck", "can't move", "can't leave", "glued", "pinned", "trapped", "confined"],
        "duration_extended": ["all day", "all morning", "whole day", "haven't moved", "hours", "stretched"],
        "physical_discomfort": [
            "back pain", "back ache", "neck pain", "neck stiffness", "shoulder pain", "shoulder tension",
            "headache", "migraine", "tension headache", "stiff neck", "sore back", "aching back"
        ],
        "mental_fog": [
            "brain fog", "mental fog", "can't think", "hard to focus", "can't concentrate",
            "fuzzy", "cloudy", "scattered thoughts", "can't remember", "memory issues"
        ],
        "energy_loss": [
            "exhausted", "drained", "depleted", "burnt out", "no energy", "fatigued",
            "worn out", "wiped out", "dead inside", "running on empty"
        ],
        "circulation_issues": [
            "numb", "tingling", "poor circulation", "leg cramps", "pins and needles",
            "tight", "tension", "cramped", "cold hands", "cold feet"
        ]
    }
    
    # Risk severity markers
    HIGH_SEVERITY_PHRASES = [
        "can't do this anymore",
        "at my breaking point",
        "completely overwhelmed",
        "losing it",
        "falling apart",
        "not sustainable",
        "unsustainable",
        "pushing too hard",
        "work-life balance",
        "no personal time"
    ]
    
    MODERATE_SEVERITY_PHRASES = [
        "struggling",
        "having a hard time",
        "difficult to",
        "barely managing",
        "getting worse",
        "not getting better",
        "persistent",
        "ongoing",
        "chronic"
    ]

    def __init__(self):
        """Initialize sedentary analyzer"""
        logger.info("Sedentary Behavior Analyzer initialized")

    def analyze_text(self, text: str) -> Dict:
        """
        Analyze text for sedentary behavior indicators
        
        Args:
            text: User's emotional description
            
        Returns:
            Dict with sedentary analysis results
        """
        text_lower = text.lower()
        
        # Find all sedentary indicators
        indicators_found = self._find_indicators(text_lower)
        
        # Calculate sedentary score
        sedentary_score = self._calculate_sedentary_score(indicators_found)
        
        # Detect severity
        severity = self._detect_severity(text_lower, indicators_found)
        
        return {
            "has_sedentary_indicators": len(indicators_found["all"]) > 0,
            "sedentary_score": sedentary_score,
            "indicators_found": indicators_found,
            "severity": severity,
            "recommendation": self._get_recommendation(sedentary_score, severity),
            "required_intervention": sedentary_score > 0.6
        }

    def _find_indicators(self, text_lower: str) -> Dict[str, List[str]]:
        """
        Find all sedentary indicators in text
        
        Returns:
            Dict mapping category to found keywords
        """
        found = {
            "all": [],
            "desk_work": [],
            "immobility": [],
            "duration": [],
            "physical_discomfort": [],
            "mental_fog": [],
            "energy_loss": [],
            "circulation": []
        }
        
        for category, keywords in self.SEDENTARY_KEYWORDS.items():
            category_found = []
            for keyword in keywords:
                if keyword in text_lower:
                    category_found.append(keyword)
                    found["all"].append(keyword)
            
            # Map to simplified category names
            cat_map = {
                "desk_work": "desk_work",
                "immobility": "immobility",
                "duration_extended": "duration",
                "physical_discomfort": "physical_discomfort",
                "mental_fog": "mental_fog",
                "energy_loss": "energy_loss",
                "circulation_issues": "circulation"
            }
            
            if category in cat_map:
                found[cat_map[category]] = category_found
        
        logger.info(f"Found {len(found['all'])} sedentary indicators")
        return found

    def _calculate_sedentary_score(self, indicators: Dict) -> float:
        """
        Calculate sedentary burnout score (0.0-1.0)
        
        Scoring logic:
        - Desk work found: +0.2
        - Immobility/constraint: +0.2
        - Extended duration: +0.2
        - Physical discomfort: +0.2
        - Mental fog: +0.15
        - Energy loss: +0.15
        - Circulation issues: +0.1
        """
        score = 0.0
        
        # Base contributions from each category
        if indicators["desk_work"]:
            score += 0.2
        if indicators["immobility"]:
            score += 0.2
        if indicators["duration"]:
            score += 0.2
        if indicators["physical_discomfort"]:
            score += 0.2
        if indicators["mental_fog"]:
            score += 0.15
        if indicators["energy_loss"]:
            score += 0.15
        if indicators["circulation"]:
            score += 0.1
        
        # Bonus for multiple categories (indicates compounded burnout)
        num_categories = sum(1 for cat in [
            "desk_work", "immobility", "duration", "physical_discomfort",
            "mental_fog", "energy_loss", "circulation"
        ] if indicators[cat])
        
        if num_categories >= 3:
            score += 0.2  # Multiple indicators = higher burnout
        if num_categories >= 5:
            score += 0.1  # Severe: 5+ categories
        
        return float(min(max(score, 0.0), 1.0))  # Clamp to 0-1

    def _detect_severity(self, text_lower: str, indicators: Dict) -> str:
        """
        Detect overall severity level
        """
        num_indicators = len(indicators["all"])
        
        # Check for high severity phrases
        for phrase in self.HIGH_SEVERITY_PHRASES:
            if phrase in text_lower:
                return "critical"
        
        # Check for moderate severity phrases
        for phrase in self.MODERATE_SEVERITY_PHRASES:
            if phrase in text_lower:
                if num_indicators >= 3:
                    return "high"
                else:
                    return "moderate"
        
        # Score-based severity
        if num_indicators >= 5:
            return "high"
        elif num_indicators >= 3:
            return "moderate"
        elif num_indicators >= 1:
            return "mild"
        else:
            return "low"

    def _get_recommendation(self, sedentary_score: float, severity: str) -> str:
        """
        Get personalized recommendation based on sedentary analysis
        """
        if sedentary_score >= 0.7 or severity == "critical":
            return (
                "🚨 IMMEDIATE ACTION REQUIRED:\n"
                "1. Stand up RIGHT NOW and move for 5-10 minutes\n"
                "2. Do full body stretches (neck, shoulders, back, legs)\n"
                "3. Walk around - change location if possible\n"
                "4. Drink water and get fresh air\n"
                "5. If this feeling persists, please reach out to a mental health professional"
            )
        elif sedentary_score >= 0.5 or severity == "high":
            return (
                "⚠️  HIGH PRIORITY:\n"
                "1. Take a 15-minute break from your desk/current activity\n"
                "2. Walk around, do light stretching\n"
                "3. Practice the provided micro-movement exercise\n"
                "4. Change your work environment (move to different room, etc.)\n"
                "5. Set a timer for movement breaks every 60-90 minutes"
            )
        elif sedentary_score >= 0.3 or severity == "moderate":
            return (
                "✓ RECOMMENDED ACTIONS:\n"
                "1. Take a 10-minute break soon\n"
                "2. Do gentle neck/shoulder stretches\n"
                "3. Stand and stretch every 1-2 hours\n"
                "4. Stay hydrated throughout the day\n"
                "5. Consider a short walk outdoors"
            )
        else:
            return (
                "✓ MAINTAIN GOOD HABITS:\n"
                "1. Continue taking regular movement breaks\n"
                "2. Stay active and maintain good posture\n"
                "3. Keep up with hydration and rest\n"
                "4. Monitor for signs of increased fatigue"
            )

    def correlate_with_vocal_fatigue(
        self,
        sedentary_score: float,
        vocal_fatigue_score: float
    ) -> Dict[str, any]:
        """
        CORE NOVELTY: Correlate sedentary behavior with vocal fatigue
        This creates the unique "Sedentary Burnout Index"
        
        Args:
            sedentary_score: Text-based sedentary indicator score (0-1)
            vocal_fatigue_score: Audio-based vocal fatigue score (0-1)
            
        Returns:
            Dict with correlation analysis and burnout index
        """
        
        # Weighted combination: both need to be elevated for high correlation
        # This ensures we're detecting ACTUAL sedentary fatigue, not just vocal issues
        combined_burnout_index = (sedentary_score * 0.5) + (vocal_fatigue_score * 0.5)
        
        # Correlation strength: both high = strong correlation
        if sedentary_score > 0.6 and vocal_fatigue_score > 0.6:
            correlation_type = "Strong Sedentary Burnout Pattern"
            risk_level = "CRITICAL"
        elif sedentary_score > 0.5 and vocal_fatigue_score > 0.5:
            correlation_type = "Moderate Sedentary Burnout Pattern"
            risk_level = "HIGH"
        elif sedentary_score > 0.4 or vocal_fatigue_score > 0.4:
            correlation_type = "Early Signs of Sedentary Fatigue"
            risk_level = "MODERATE"
        else:
            correlation_type = "Low Sedentary Burnout Risk"
            risk_level = "LOW"
        
        return {
            "sedentary_burnout_index": float(combined_burnout_index),
            "correlation_type": correlation_type,
            "risk_level": risk_level,
            "confidence": float(
                (abs(sedentary_score - vocal_fatigue_score) < 0.3) * 1.0 +
                0.5 * (sedentary_score > 0.5 or vocal_fatigue_score > 0.5)
            ),
            "interpretation": (
                f"Strong evidence of sedentary burnout: Your text and vocal patterns both indicate "
                f"physical exhaustion from prolonged immobility. This is your body signaling the need "
                f"for movement and rest."
                if correlation_type.startswith("Strong")
                else "Sedentary and vocal fatigue patterns detected, though less pronounced."
                if correlation_type.startswith("Moderate")
                else "Some signs of sedentary fatigue; monitor and take preventive action."
                if correlation_type.startswith("Early")
                else "Your patterns do not currently indicate significant sedentary burnout."
            )
        }
