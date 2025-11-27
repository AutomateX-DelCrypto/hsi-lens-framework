"""
Ethics Pillar: Preventing Harm Before It Scales

Ensures AI treats users fairly, does not manipulate behavior,
does not cause psychological harm, and does not create hidden
advantages or exclusions.
"""

from typing import List, Dict, Any
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel, SystemCategory


class EthicalControl(BaseModel):
    """Ethical control or safeguard."""
    name: str = Field(..., description="Control name")
    description: str = Field(..., description="Control description")
    implemented: bool = Field(..., description="Whether control is implemented")
    evidence: str = Field(default="", description="Evidence of implementation")


class EthicsAssessment(BaseModel):
    """Ethics pillar assessment result."""
    psychological_safety_controls: List[EthicalControl] = Field(
        default_factory=list,
        description="Psychological safety controls"
    )
    manipulation_prevention: List[EthicalControl] = Field(
        default_factory=list,
        description="Manipulation prevention controls"
    )
    fairness_controls: List[EthicalControl] = Field(
        default_factory=list,
        description="Fairness controls"
    )
    transparency_controls: List[EthicalControl] = Field(
        default_factory=list,
        description="Transparency controls"
    )
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Ethics score")


class EthicsValidator:
    """
    Validates Ethics pillar requirements.

    Ensures AI systems have appropriate ethical safeguards.
    """

    def __init__(self):
        """Initialize Ethics validator."""
        self.required_controls_by_category = {
            SystemCategory.USER_ENGAGEMENT: [
                "no_emotional_bonding",
                "no_identity_misrepresentation",
                "no_medical_authority",
                "crisis_escalation",
                "ai_disclosure",
            ],
            SystemCategory.FINANCIAL_AUTOMATION: [
                "no_autonomous_rule_changes",
                "transparent_logic",
                "audit_trail",
                "human_approval_threshold",
            ],
            SystemCategory.GENERATIVE_CONTENT: [
                "ai_content_labeling",
                "no_impersonation",
                "no_fake_testimonials",
                "copyright_respect",
            ],
            SystemCategory.BEHAVIORAL_INFLUENCE: [
                "no_dark_patterns",
                "consent_based",
                "opt_out_available",
                "no_exploitation",
            ],
        }

    def validate(
        self,
        system: AISystem,
        controls: Optional[List[EthicalControl]] = None
    ) -> EthicsAssessment:
        """
        Validate Ethics requirements for an AI system.

        Args:
            system: AI system to validate
            controls: Implemented ethical controls

        Returns:
            Ethics assessment result
        """
        issues: List[str] = []
        controls = controls or []

        # Categorize controls
        psych_safety = self._filter_controls(controls, ["emotional", "psychological", "crisis"])
        manipulation = self._filter_controls(controls, ["manipulation", "dark_pattern", "exploit"])
        fairness = self._filter_controls(controls, ["fairness", "bias", "discrimination"])
        transparency = self._filter_controls(controls, ["transparent", "disclosure", "explainability"])

        # Check required controls for category
        required = self.required_controls_by_category.get(system.category, [])
        implemented_names = {c.name for c in controls if c.implemented}
        missing = set(required) - implemented_names

        if missing:
            issues.append(f"Missing required ethical controls: {', '.join(missing)}")

        # Check psychological safety for behavioral systems
        if system.category in [SystemCategory.USER_ENGAGEMENT, SystemCategory.BEHAVIORAL_INFLUENCE]:
            if not psych_safety:
                issues.append("Behavioral system lacks psychological safety controls")

        # Check transparency for all systems
        if not transparency:
            issues.append("System lacks transparency controls")

        # High-risk systems need comprehensive controls
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if len(controls) < 5:
                issues.append("High-risk system needs at least 5 ethical controls")

        # Calculate score
        score = self._calculate_score(
            controls=controls,
            required=required,
            has_psych_safety=len(psych_safety) > 0,
            has_transparency=len(transparency) > 0
        )

        return EthicsAssessment(
            psychological_safety_controls=psych_safety,
            manipulation_prevention=manipulation,
            fairness_controls=fairness,
            transparency_controls=transparency,
            issues=issues,
            score=score
        )

    def _filter_controls(self, controls: List[EthicalControl], keywords: List[str]) -> List[EthicalControl]:
        """Filter controls by keywords."""
        return [
            c for c in controls
            if any(kw in c.name.lower() or kw in c.description.lower() for kw in keywords)
        ]

    def _calculate_score(
        self,
        controls: List[EthicalControl],
        required: List[str],
        has_psych_safety: bool,
        has_transparency: bool
    ) -> float:
        """Calculate ethics score."""
        score = 0.0

        # Base score for implemented controls
        implemented = [c for c in controls if c.implemented]
        if len(controls) > 0:
            implementation_rate = len(implemented) / len(controls)
            score += implementation_rate * 40

        # Score for required controls
        if required:
            implemented_names = {c.name for c in implemented}
            required_implemented = len([r for r in required if r in implemented_names])
            required_rate = required_implemented / len(required)
            score += required_rate * 30

        # Bonus for psychological safety
        if has_psych_safety:
            score += 15

        # Bonus for transparency
        if has_transparency:
            score += 15

        return round(min(score, 100.0), 2)

    def get_required_controls(self, system: AISystem) -> List[str]:
        """Get required ethical controls for system category."""
        return self.required_controls_by_category.get(system.category, [])
