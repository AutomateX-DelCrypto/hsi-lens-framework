"""
Tests for HSI validators.
"""

import pytest

from hsi_lens import AISystem, RiskLevel, SystemCategory
from hsi_lens.validators import HumanFirstValidator, SocialGoodValidator, IntergenerationalValidator
from hsi_lens.validators.human_first import PrivacyControl, FairnessMetric
from hsi_lens.validators.social_good import CommunityImpact, VulnerableProtection
from hsi_lens.validators.intergenerational import LongTermConsequence, SustainabilityMetric


class TestHumanFirstValidator:
    """Test Human-First validator."""

    def setup_method(self):
        """Setup test fixtures."""
        self.validator = HumanFirstValidator()
        self.system = AISystem(
            name="Test System",
            description="Test",
            category=SystemCategory.USER_ENGAGEMENT,
            risk_level=RiskLevel.HIGH
        )

    def test_validate_with_controls(self):
        """Test validation with privacy controls."""
        privacy_controls = [
            PrivacyControl(control="data_minimization", implemented=True),
            PrivacyControl(control="consent_management", implemented=True),
            PrivacyControl(control="right_to_deletion", implemented=True),
        ]

        result = self.validator.validate(
            system=self.system,
            privacy_controls=privacy_controls,
            human_in_loop=True,
            explainability=True
        )

        assert result.score > 0
        assert len(result.privacy_controls) == 3

    def test_validate_fairness_metrics(self):
        """Test validation with fairness metrics."""
        fairness_metrics = [
            FairnessMetric(
                metric_name="demographic_parity",
                value=0.92,
                threshold=0.80,
                passes=True
            ),
        ]

        result = self.validator.validate(
            system=self.system,
            fairness_metrics=fairness_metrics
        )

        assert len(result.fairness_metrics) == 1
        assert result.fairness_metrics[0].passes


class TestSocialGoodValidator:
    """Test Social Good validator."""

    def setup_method(self):
        """Setup test fixtures."""
        self.validator = SocialGoodValidator()
        self.system = AISystem(
            name="Test System",
            description="Test",
            category=SystemCategory.BEHAVIORAL_INFLUENCE,
            risk_level=RiskLevel.HIGH
        )

    def test_validate_community_impacts(self):
        """Test validation with community impacts."""
        impacts = [
            CommunityImpact(
                community="Users",
                impact_type="positive",
                description="Improved engagement"
            ),
        ]

        result = self.validator.validate(
            system=self.system,
            community_impacts=impacts,
            equity_analysis=True
        )

        assert len(result.community_impacts) == 1
        assert result.equity_analysis

    def test_validate_vulnerable_protections(self):
        """Test validation with vulnerable protections."""
        protections = [
            VulnerableProtection(
                group="elderly",
                protection="Simple interface",
                implemented=True
            ),
        ]

        result = self.validator.validate(
            system=self.system,
            vulnerable_protections=protections
        )

        assert len(result.vulnerable_protections) == 1


class TestIntergenerationalValidator:
    """Test Intergenerational validator."""

    def setup_method(self):
        """Setup test fixtures."""
        self.validator = IntergenerationalValidator()
        self.system = AISystem(
            name="Test System",
            description="Test",
            category=SystemCategory.FINANCIAL_AUTOMATION,
            risk_level=RiskLevel.CRITICAL
        )

    def test_validate_long_term_consequences(self):
        """Test validation with long-term consequences."""
        consequences = [
            LongTermConsequence(
                timeframe="5yr",
                consequence="Market impact",
                severity="medium",
                mitigation="Regular review"
            ),
        ]

        result = self.validator.validate(
            system=self.system,
            long_term_consequences=consequences
        )

        assert len(result.long_term_consequences) == 1

    def test_validate_sustainability(self):
        """Test validation with sustainability metrics."""
        metrics = [
            SustainabilityMetric(
                metric="carbon_footprint",
                value=0.5,
                target=0.3,
                unit="kg CO2",
                meets_target=False
            ),
        ]

        result = self.validator.validate(
            system=self.system,
            sustainability_metrics=metrics
        )

        assert len(result.sustainability_metrics) == 1
        assert not result.sustainability_metrics[0].meets_target

    def test_required_timeframes(self):
        """Test required timeframes by risk level."""
        critical_frames = self.validator.get_required_timeframes(RiskLevel.CRITICAL)
        low_frames = self.validator.get_required_timeframes(RiskLevel.LOW)

        assert len(critical_frames) > len(low_frames)
        assert "100yr" in critical_frames
