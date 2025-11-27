"""
Tests for HSI assessment system.
"""

import pytest

from hsi_lens import AISystem, RiskLevel, SystemCategory
from hsi_lens.assessments import HSIAssessment
from hsi_lens.core.models import AssessmentStatus


class TestHSIAssessment:
    """Test HSI Assessment."""

    def setup_method(self):
        """Setup test fixtures."""
        self.system = AISystem(
            name="Test System",
            description="Test chatbot",
            category=SystemCategory.USER_ENGAGEMENT,
            risk_level=RiskLevel.MEDIUM
        )

    def test_basic_assessment(self):
        """Test basic assessment with minimal config."""
        assessment = HSIAssessment(self.system, {})
        result = assessment.evaluate()

        assert result.system.name == self.system.name
        assert result.scores.overall >= 0
        assert result.scores.overall <= 100
        assert result.status in AssessmentStatus

    def test_assessment_with_config(self):
        """Test assessment with configuration."""
        config = {
            "human_first": {
                "human_in_loop": True,
                "explainability": True
            },
            "social_good": {
                "equity_analysis": True
            }
        }

        assessment = HSIAssessment(self.system, config)
        result = assessment.evaluate()

        assert result.scores.human_first > 0
        assert isinstance(result.recommendations, list)

    def test_high_risk_system_thresholds(self):
        """Test that high-risk systems have stricter thresholds."""
        high_risk_system = AISystem(
            name="Critical System",
            description="Financial automation",
            category=SystemCategory.FINANCIAL_AUTOMATION,
            risk_level=RiskLevel.CRITICAL
        )

        assessment = HSIAssessment(high_risk_system, {})
        result = assessment.evaluate()

        # High-risk systems should require higher scores to pass
        assert result.requires_high_risk_review()

    def test_recommendations_generation(self):
        """Test that recommendations are generated based on scores."""
        # Create system with low scores
        assessment = HSIAssessment(self.system, {})
        result = assessment.evaluate()

        # Should have recommendations for improvement
        if result.scores.overall < 75:
            assert len(result.recommendations) > 0
