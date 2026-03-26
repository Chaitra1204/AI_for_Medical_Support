"""
Unit tests for sedentary analyzer
"""

import pytest
from ml_logic.sedentary_analyzer import SedentaryAnalyzer


def test_sedentary_keyword_detection():
    """Test detection of sedentary keywords"""
    analyzer = SedentaryAnalyzer()
    result = analyzer.analyze_text("I've been stuck at my desk all day with back pain")
    
    assert result["has_sedentary_indicators"] == True
    assert result["sedentary_score"] > 0.3
    assert len(result["indicators_found"]["all"]) > 0


def test_high_severity_detection():
    """Test high severity detection"""
    analyzer = SedentaryAnalyzer()
    result = analyzer.analyze_text("I'm at my breaking point sitting here all day")
    
    assert result["severity"] in ["high", "critical"]


def test_correlation_strong_burnout():
    """Test strong sedentary-vocal fatigue correlation"""
    analyzer = SedentaryAnalyzer()
    correlation = analyzer.correlate_with_vocal_fatigue(
        sedentary_score=0.8,
        vocal_fatigue_score=0.75
    )
    
    assert correlation["risk_level"] == "CRITICAL"
    assert "Strong" in correlation["correlation_type"]


def test_correlation_low_burnout():
    """Test low burnout correlation"""
    analyzer = SedentaryAnalyzer()
    correlation = analyzer.correlate_with_vocal_fatigue(
        sedentary_score=0.2,
        vocal_fatigue_score=0.15
    )
    
    assert correlation["risk_level"] == "LOW"


def test_no_sedentary_indicators():
    """Test text with no sedentary indicators"""
    analyzer = SedentaryAnalyzer()
    result = analyzer.analyze_text("I went for a walk today and felt great")
    
    assert result["has_sedentary_indicators"] == False
    assert result["sedentary_score"] < 0.3


def test_multiple_category_detection():
    """Test detection of multiple sedentary categories"""
    analyzer = SedentaryAnalyzer()
    result = analyzer.analyze_text(
        "Been at desk all day. Back pain and brain fog. Exhausted. Can't move."
    )
    
    # Should detect multiple categories
    num_categories = sum(1 for cat in [
        "desk_work", "physical_discomfort", "mental_fog",
        "energy_loss", "immobility"
    ] if result["indicators_found"][cat])
    
    assert num_categories >= 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
