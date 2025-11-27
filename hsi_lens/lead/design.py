"""
Design with Inclusivity Pillar: Who Benefits and Who Is Protected

Ensures AI systems work for real human diversity, do not privilege
a narrow user profile, do not exclude through language, ability,
income, or culture, and actively protect vulnerable users.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class AccessibilityControl(BaseModel):
    """Accessibility control or feature."""
    category: str = Field(..., description="Category: visual, motor, cognitive, language")
    feature: str = Field(..., description="Specific accessibility feature")
    implemented: bool = Field(..., description="Whether feature is implemented")
    standard: str = Field(default="", description="Accessibility standard (WCAG, etc.)")


class InclusivityControl(BaseModel):
    """Inclusivity control or safeguard."""
    dimension: str = Field(..., description="Dimension: demographic, economic, cultural, ability")
    control: str = Field(..., description="Specific inclusivity control")
    implemented: bool = Field(..., description="Whether control is implemented")
    protected_groups: List[str] = Field(default_factory=list, description="Protected user groups")


class DesignInclusivityAssessment(BaseModel):
    """Design with Inclusivity pillar assessment result."""
    accessibility_controls: List[AccessibilityControl] = Field(
        default_factory=list,
        description="Accessibility controls"
    )
    inclusivity_controls: List[InclusivityControl] = Field(
        default_factory=list,
        description="Inclusivity controls"
    )
    vulnerable_protections: List[str] = Field(
        default_factory=list,
        description="Protections for vulnerable users"
    )
    language_support: List[str] = Field(
        default_factory=list,
        description="Supported languages"
    )
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Inclusivity score")


class DesignInclusivityValidator:
    """
    Validates Design with Inclusivity pillar requirements.

    Ensures AI systems are accessible and inclusive.
    """

    def __init__(self):
        """Initialize Design Inclusivity validator."""
        self.required_accessibility = {
            "visual": ["high_contrast", "screen_reader_support", "text_resizing"],
            "motor": ["keyboard_navigation", "touch_targets", "no_time_pressure"],
            "cognitive": ["clear_language", "consistent_layout", "error_prevention"],
            "language": ["multilingual_support", "plain_language", "local_context"],
        }

        self.vulnerable_groups = [
            "physical_limitations",
            "mental_health_sensitivity",
            "financial_vulnerability",
            "low_digital_literacy",
            "elderly_users",
            "children",
        ]

    def validate(
        self,
        system: AISystem,
        accessibility_controls: Optional[List[AccessibilityControl]] = None,
        inclusivity_controls: Optional[List[InclusivityControl]] = None,
        language_support: Optional[List[str]] = None,
    ) -> DesignInclusivityAssessment:
        """
        Validate Design with Inclusivity requirements for an AI system.

        Args:
            system: AI system to validate
            accessibility_controls: Accessibility features
            inclusivity_controls: Inclusivity controls
            language_support: Supported languages

        Returns:
            Design Inclusivity assessment result
        """
        issues: List[str] = []
        accessibility_controls = accessibility_controls or []
        inclusivity_controls = inclusivity_controls or []
        language_support = language_support or ["en"]

        # Check accessibility coverage
        accessibility_categories = {c.category for c in accessibility_controls if c.implemented}
        required_categories = set(self.required_accessibility.keys())
        missing_categories = required_categories - accessibility_categories

        if missing_categories:
            issues.append(f"Missing accessibility categories: {', '.join(missing_categories)}")

        # Check language support
        if len(language_support) < 2:
            issues.append("Limited language support (recommend at least 2 languages)")

        # Check vulnerable group protections
        protected_groups = set()
        for control in inclusivity_controls:
            protected_groups.update(control.protected_groups)

        vulnerable_coverage = len(protected_groups) / len(self.vulnerable_groups) if self.vulnerable_groups else 0
        if vulnerable_coverage < 0.5:
            issues.append("Insufficient protection for vulnerable user groups")

        # Check demographic fairness testing
        has_fairness_testing = any(
            "fairness" in c.control.lower() or "bias" in c.control.lower()
            for c in inclusivity_controls
        )
        if not has_fairness_testing:
            issues.append("No demographic fairness testing documented")

        # High-risk systems need comprehensive inclusivity
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if len(accessibility_controls) < 6:
                issues.append("High-risk system needs at least 6 accessibility controls")
            if len(inclusivity_controls) < 4:
                issues.append("High-risk system needs at least 4 inclusivity controls")

        # Calculate score
        score = self._calculate_score(
            accessibility_controls=accessibility_controls,
            inclusivity_controls=inclusivity_controls,
            language_support=language_support,
            vulnerable_coverage=vulnerable_coverage,
        )

        return DesignInclusivityAssessment(
            accessibility_controls=accessibility_controls,
            inclusivity_controls=inclusivity_controls,
            vulnerable_protections=list(protected_groups),
            language_support=language_support,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        accessibility_controls: List[AccessibilityControl],
        inclusivity_controls: List[InclusivityControl],
        language_support: List[str],
        vulnerable_coverage: float,
    ) -> float:
        """Calculate inclusivity score."""
        score = 0.0

        # Accessibility (40% weight)
        if accessibility_controls:
            implemented = [c for c in accessibility_controls if c.implemented]
            accessibility_rate = len(implemented) / len(accessibility_controls)
            score += accessibility_rate * 40

        # Inclusivity controls (30% weight)
        if inclusivity_controls:
            implemented = [c for c in inclusivity_controls if c.implemented]
            inclusivity_rate = len(implemented) / len(inclusivity_controls)
            score += inclusivity_rate * 30

        # Language support (15% weight)
        # Score: 5 points for 1 lang, 10 for 2, 15 for 3+
        lang_score = min(len(language_support) * 5, 15)
        score += lang_score

        # Vulnerable group protection (15% weight)
        score += vulnerable_coverage * 15

        return round(min(score, 100.0), 2)

    def get_required_accessibility(self) -> Dict[str, List[str]]:
        """Get required accessibility features by category."""
        return self.required_accessibility

    def get_vulnerable_groups(self) -> List[str]:
        """Get list of vulnerable user groups to consider."""
        return self.vulnerable_groups
