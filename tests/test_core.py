"""
Tests for core framework functionality.
"""

import pytest
from datetime import datetime

from hsi_lens import HSIFramework, AISystem, RiskLevel, SystemCategory, HSIScore
from hsi_lens.core.models import AssessmentStatus, AssessmentResult


class TestAISystem:
    """Test AISystem model."""

    def test_create_system(self):
        """Test creating an AI system."""
        system = AISystem(
            name="Test System",
            description="Test description",
            category=SystemCategory.USER_ENGAGEMENT,
            risk_level=RiskLevel.HIGH,
            stakeholders=["users", "team"],
            deployment_stage="development"
        )

        assert system.name == "Test System"
        assert system.category == SystemCategory.USER_ENGAGEMENT
        assert system.risk_level == RiskLevel.HIGH
        assert len(system.stakeholders) == 2

    def test_invalid_deployment_stage(self):
        """Test that invalid deployment stage raises error."""
        with pytest.raises(ValueError):
            AISystem(
                name="Test",
                description="Test",
                category=SystemCategory.USER_ENGAGEMENT,
                risk_level=RiskLevel.LOW,
                deployment_stage="invalid"
            )


class TestHSIScore:
    """Test HSI scoring."""

    def test_calculate_overall(self):
        """Test overall score calculation."""
        score = HSIScore.calculate_overall(
            human_first=80.0,
            social_good=85.0,
            intergenerational=75.0
        )

        assert 75.0 <= score <= 85.0
        assert isinstance(score, float)

    def test_custom_weights(self):
        """Test custom weight calculation."""
        score = HSIScore.calculate_overall(
            human_first=80.0,
            social_good=85.0,
            intergenerational=75.0,
            weights={
                "human_first": 0.5,
                "social_good": 0.3,
                "intergenerational": 0.2
            }
        )

        expected = (80 * 0.5) + (85 * 0.3) + (75 * 0.2)
        assert score == round(expected, 2)


class TestHSIFramework:
    """Test HSI Framework."""

    def setup_method(self):
        """Setup test fixtures."""
        self.framework = HSIFramework()
        self.system = AISystem(
            name="Test System",
            description="Test",
            category=SystemCategory.USER_ENGAGEMENT,
            risk_level=RiskLevel.MEDIUM
        )

    def test_register_system(self):
        """Test system registration."""
        self.framework.register_system(self.system)

        assert self.system.name in self.framework.systems
        assert self.framework.get_system(self.system.name) == self.system

    def test_list_systems_filter(self):
        """Test system listing with filters."""
        # Register multiple systems
        system1 = AISystem(
            name="System 1",
            description="Test",
            category=SystemCategory.USER_ENGAGEMENT,
            risk_level=RiskLevel.HIGH
        )
        system2 = AISystem(
            name="System 2",
            description="Test",
            category=SystemCategory.FINANCIAL_AUTOMATION,
            risk_level=RiskLevel.LOW
        )

        self.framework.register_system(system1)
        self.framework.register_system(system2)

        # Filter by risk level
        high_risk = self.framework.list_systems(risk_level=RiskLevel.HIGH)
        assert len(high_risk) == 1
        assert high_risk[0].name == "System 1"

    def test_record_assessment(self):
        """Test recording assessment."""
        self.framework.register_system(self.system)

        result = AssessmentResult(
            system=self.system,
            scores=HSIScore(
                human_first=80.0,
                social_good=85.0,
                intergenerational=75.0,
                overall=80.0
            ),
            status=AssessmentStatus.PASS,
            timestamp=datetime.now()
        )

        self.framework.record_assessment(result)

        latest = self.framework.get_latest_assessment(self.system.name)
        assert latest == result

    def test_generate_trust_report(self):
        """Test trust report generation."""
        self.framework.register_system(self.system)

        report = self.framework.generate_trust_report()

        assert "systems" in report
        assert "assessments" in report
        assert "incidents" in report
        assert report["systems"]["total"] == 1
