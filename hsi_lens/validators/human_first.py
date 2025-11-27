"""
Human-First Validator.

Validates that AI systems prioritize human empowerment, dignity, and agency.
Checks for data privacy, consent, algorithmic fairness, accessibility,
human-in-the-loop safeguards, and psychological safety.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class PrivacyControl(BaseModel):
    """Privacy and consent control."""
    control: str = Field(..., description="Privacy control description")
    implemented: bool = Field(..., description="Implementation status")
    standard: str = Field(default="", description="Standard (GDPR, CCPA, etc.)")


class FairnessMetric(BaseModel):
    """Fairness or bias metric."""
    metric_name: str = Field(..., description="Metric name (demographic parity, etc.)")
    value: float = Field(..., description="Metric value")
    threshold: float = Field(..., description="Acceptable threshold")
    passes: bool = Field(..., description="Whether metric passes threshold")


class PsychologicalSafety(BaseModel):
    """Psychological safety control."""
    control: str = Field(..., description="Safety control description")
    implemented: bool = Field(..., description="Implementation status")
    category: str = Field(..., description="Category: dependency, authority, crisis, burnout")


class HumanFirstAssessment(BaseModel):
    """Human-First pillar assessment result."""
    privacy_controls: List[PrivacyControl] = Field(
        default_factory=list,
        description="Privacy controls"
    )
    fairness_metrics: List[FairnessMetric] = Field(
        default_factory=list,
        description="Fairness metrics"
    )
    psychological_safety: List[PsychologicalSafety] = Field(
        default_factory=list,
        description="Psychological safety controls"
    )
    human_in_loop: bool = Field(default=False, description="Human-in-the-loop enabled")
    explainability: bool = Field(default=False, description="Explainability implemented")
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Human-First score")


class HumanFirstValidator:
    """
    Validates Human-First pillar requirements.

    Ensures AI systems prioritize human dignity and agency.
    """

    def __init__(self):
        """Initialize Human-First validator."""
        self.required_privacy_controls = [
            "data_minimization",
            "consent_management",
            "right_to_deletion",
            "data_encryption",
            "access_controls",
        ]

        self.required_psych_safety = [
            "no_emotional_bonding",
            "crisis_escalation",
            "burnout_detection",
            "no_authority_confusion",
        ]

    def validate(
        self,
        system: AISystem,
        privacy_controls: Optional[List[PrivacyControl]] = None,
        fairness_metrics: Optional[List[FairnessMetric]] = None,
        psychological_safety: Optional[List[PsychologicalSafety]] = None,
        human_in_loop: bool = False,
        explainability: bool = False,
    ) -> HumanFirstAssessment:
        """
        Validate Human-First requirements for an AI system.

        Args:
            system: AI system to validate
            privacy_controls: Privacy and consent controls
            fairness_metrics: Fairness and bias metrics
            psychological_safety: Psychological safety controls
            human_in_loop: Whether human-in-the-loop is implemented
            explainability: Whether explainability is implemented

        Returns:
            Human-First assessment result
        """
        issues: List[str] = []
        privacy_controls = privacy_controls or []
        fairness_metrics = fairness_metrics or []
        psychological_safety = psychological_safety or []

        # Check privacy controls
        implemented_privacy = {c.control for c in privacy_controls if c.implemented}
        missing_privacy = [r for r in self.required_privacy_controls if r not in implemented_privacy]

        if missing_privacy:
            issues.append(f"Missing required privacy controls: {', '.join(missing_privacy)}")

        # Check fairness metrics
        if fairness_metrics:
            failing_metrics = [m for m in fairness_metrics if not m.passes]
            if failing_metrics:
                issues.append(f"Fairness metrics failing: {len(failing_metrics)} out of {len(fairness_metrics)}")
        else:
            issues.append("No fairness metrics defined or measured")

        # Check psychological safety
        implemented_psych = {p.control for p in psychological_safety if p.implemented}
        missing_psych = [r for r in self.required_psych_safety if r not in implemented_psych]

        if missing_psych:
            issues.append(f"Missing psychological safety controls: {', '.join(missing_psych)}")

        # Check human-in-the-loop for high-risk systems
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not human_in_loop:
                issues.append("High-risk system requires human-in-the-loop")

        # Check explainability
        if not explainability:
            issues.append("System lacks explainability mechanisms")

        # Calculate score
        score = self._calculate_score(
            privacy_controls=privacy_controls,
            fairness_metrics=fairness_metrics,
            psychological_safety=psychological_safety,
            human_in_loop=human_in_loop,
            explainability=explainability,
        )

        return HumanFirstAssessment(
            privacy_controls=privacy_controls,
            fairness_metrics=fairness_metrics,
            psychological_safety=psychological_safety,
            human_in_loop=human_in_loop,
            explainability=explainability,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        privacy_controls: List[PrivacyControl],
        fairness_metrics: List[FairnessMetric],
        psychological_safety: List[PsychologicalSafety],
        human_in_loop: bool,
        explainability: bool,
    ) -> float:
        """Calculate Human-First score."""
        score = 0.0

        # Privacy controls (25% weight)
        if privacy_controls:
            implemented = [c for c in privacy_controls if c.implemented]
            privacy_rate = len(implemented) / len(privacy_controls)
            score += privacy_rate * 25

        # Fairness metrics (25% weight)
        if fairness_metrics:
            passing = [m for m in fairness_metrics if m.passes]
            fairness_rate = len(passing) / len(fairness_metrics)
            score += fairness_rate * 25

        # Psychological safety (20% weight)
        if psychological_safety:
            implemented = [p for p in psychological_safety if p.implemented]
            psych_rate = len(implemented) / len(psychological_safety)
            score += psych_rate * 20

        # Human-in-the-loop (15% weight)
        if human_in_loop:
            score += 15

        # Explainability (15% weight)
        if explainability:
            score += 15

        return round(score, 2)

    def get_required_controls(self) -> Dict[str, List[str]]:
        """Get all required Human-First controls."""
        return {
            "privacy": self.required_privacy_controls,
            "psychological_safety": self.required_psych_safety,
        }
