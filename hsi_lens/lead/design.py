"""
Design with Inclusivity Pillar: Who Benefits and Who Is Protected

Ensures AI systems work for real human diversity, do not privilege
a narrow user profile, do not exclude through language, ability,
income, or culture, and actively protect vulnerable users.
"""

from typing import List, Dict, Any, Optional, Set
from pydantic import BaseModel, Field
from enum import Enum

from hsi_lens.core.models import AISystem, RiskLevel


class UniversalDesignPrinciple(str, Enum):
    """Universal design principles for AI systems."""
    EQUITABLE_USE = "equitable_use"
    FLEXIBILITY_IN_USE = "flexibility_in_use"
    SIMPLE_AND_INTUITIVE = "simple_and_intuitive"
    PERCEPTIBLE_INFORMATION = "perceptible_information"
    TOLERANCE_FOR_ERROR = "tolerance_for_error"
    LOW_PHYSICAL_EFFORT = "low_physical_effort"
    SIZE_AND_SPACE = "size_and_space"


class CulturalDimension(str, Enum):
    """Cultural dimensions to consider in design."""
    LANGUAGE_LOCALIZATION = "language_localization"
    CULTURAL_SENSITIVITY = "cultural_sensitivity"
    REGIONAL_CONTEXT = "regional_context"
    TIME_AND_DATE_FORMATS = "time_and_date_formats"
    CURRENCY_AND_UNITS = "currency_and_units"
    SYMBOLS_AND_IMAGERY = "symbols_and_imagery"


class BarrierType(str, Enum):
    """Types of barriers that may exclude users."""
    TECHNICAL = "technical"  # Requires specific devices/software
    ECONOMIC = "economic"  # Cost barriers
    COGNITIVE = "cognitive"  # Complexity barriers
    PHYSICAL = "physical"  # Physical ability barriers
    LINGUISTIC = "linguistic"  # Language barriers
    CULTURAL = "cultural"  # Cultural context barriers


class DemographicAttribute(str, Enum):
    """Demographic attributes for representation analysis."""
    AGE = "age"
    GENDER = "gender"
    ETHNICITY = "ethnicity"
    GEOGRAPHY = "geography"
    INCOME_LEVEL = "income_level"
    EDUCATION_LEVEL = "education_level"
    ABILITY_STATUS = "ability_status"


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
    universal_design_principles: Set[UniversalDesignPrinciple] = Field(
        default_factory=set,
        description="Universal design principles implemented"
    )
    cultural_dimensions: Set[CulturalDimension] = Field(
        default_factory=set,
        description="Cultural dimensions addressed"
    )
    identified_barriers: Dict[BarrierType, List[str]] = Field(
        default_factory=dict,
        description="Identified barriers by type"
    )
    demographic_representation: Dict[DemographicAttribute, float] = Field(
        default_factory=dict,
        description="Demographic representation scores (0-100)"
    )
    has_benefit_analysis: bool = Field(
        default=False,
        description="Benefit distribution analysis conducted"
    )
    has_barrier_mitigation: bool = Field(
        default=False,
        description="Barrier mitigation plan exists"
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
        universal_design_principles: Optional[Set[UniversalDesignPrinciple]] = None,
        cultural_dimensions: Optional[Set[CulturalDimension]] = None,
        identified_barriers: Optional[Dict[BarrierType, List[str]]] = None,
        demographic_representation: Optional[Dict[DemographicAttribute, float]] = None,
        has_benefit_analysis: bool = False,
        has_barrier_mitigation: bool = False,
    ) -> DesignInclusivityAssessment:
        """
        Validate Design with Inclusivity requirements for an AI system.

        Args:
            system: AI system to validate
            accessibility_controls: Accessibility features
            inclusivity_controls: Inclusivity controls
            language_support: Supported languages
            universal_design_principles: Universal design principles implemented
            cultural_dimensions: Cultural dimensions addressed
            identified_barriers: Identified barriers by type
            demographic_representation: Demographic representation scores
            has_benefit_analysis: Benefit distribution analysis conducted
            has_barrier_mitigation: Barrier mitigation plan exists

        Returns:
            Design Inclusivity assessment result
        """
        issues: List[str] = []
        accessibility_controls = accessibility_controls or []
        inclusivity_controls = inclusivity_controls or []
        language_support = language_support or ["en"]
        universal_design_principles = universal_design_principles or set()
        cultural_dimensions = cultural_dimensions or set()
        identified_barriers = identified_barriers or {}
        demographic_representation = demographic_representation or {}

        # Check accessibility coverage
        accessibility_categories = {c.category for c in accessibility_controls if c.implemented}
        required_categories = set(self.required_accessibility.keys())
        missing_categories = required_categories - accessibility_categories

        if missing_categories:
            issues.append(f"Missing accessibility categories: {', '.join(missing_categories)}")

        # Check universal design principles
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if len(universal_design_principles) < 5:
                issues.append("High-risk system should implement at least 5 universal design principles")

        # Check language support
        if len(language_support) < 2:
            issues.append("Limited language support (recommend at least 2 languages)")

        # Check cultural dimensions for global systems
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if len(cultural_dimensions) < 3:
                issues.append("Global high-risk system should address at least 3 cultural dimensions")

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

        # Check demographic representation
        if demographic_representation:
            low_representation = {k: v for k, v in demographic_representation.items() if v < 50}
            if low_representation:
                attrs = [attr.value for attr in low_representation.keys()]
                issues.append(f"Low demographic representation in: {', '.join(attrs)}")

        # Check barrier identification and mitigation
        if identified_barriers:
            if not has_barrier_mitigation:
                issues.append("Barriers identified but no mitigation plan documented")

            # Check if critical barriers are addressed
            critical_barriers = [BarrierType.TECHNICAL, BarrierType.ECONOMIC, BarrierType.COGNITIVE]
            unaddressed_critical = [b for b in critical_barriers if b in identified_barriers and identified_barriers[b]]
            if unaddressed_critical and not has_barrier_mitigation:
                barrier_names = [b.value for b in unaddressed_critical]
                issues.append(f"Critical barriers without mitigation: {', '.join(barrier_names)}")

        # Check benefit distribution analysis
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not has_benefit_analysis:
                issues.append("High-risk system requires benefit distribution analysis")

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
            universal_design_principles=universal_design_principles,
            cultural_dimensions=cultural_dimensions,
            demographic_representation=demographic_representation,
            has_benefit_analysis=has_benefit_analysis,
            has_barrier_mitigation=has_barrier_mitigation,
        )

        return DesignInclusivityAssessment(
            accessibility_controls=accessibility_controls,
            inclusivity_controls=inclusivity_controls,
            vulnerable_protections=list(protected_groups),
            language_support=language_support,
            universal_design_principles=universal_design_principles,
            cultural_dimensions=cultural_dimensions,
            identified_barriers=identified_barriers,
            demographic_representation=demographic_representation,
            has_benefit_analysis=has_benefit_analysis,
            has_barrier_mitigation=has_barrier_mitigation,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        accessibility_controls: List[AccessibilityControl],
        inclusivity_controls: List[InclusivityControl],
        language_support: List[str],
        vulnerable_coverage: float,
        universal_design_principles: Set[UniversalDesignPrinciple],
        cultural_dimensions: Set[CulturalDimension],
        demographic_representation: Dict[DemographicAttribute, float],
        has_benefit_analysis: bool,
        has_barrier_mitigation: bool,
    ) -> float:
        """Calculate comprehensive inclusivity score."""
        score = 0.0

        # Accessibility (25% weight)
        if accessibility_controls:
            implemented = [c for c in accessibility_controls if c.implemented]
            accessibility_rate = len(implemented) / len(accessibility_controls)
            score += accessibility_rate * 25

        # Inclusivity controls (20% weight)
        if inclusivity_controls:
            implemented = [c for c in inclusivity_controls if c.implemented]
            inclusivity_rate = len(implemented) / len(inclusivity_controls)
            score += inclusivity_rate * 20

        # Universal design principles (15% weight)
        total_principles = len(UniversalDesignPrinciple)
        principle_coverage = len(universal_design_principles) / total_principles
        score += principle_coverage * 15

        # Language support (10% weight)
        # Score: 3.3 points for 1 lang, 6.6 for 2, 10 for 3+
        lang_score = min(len(language_support) * 3.3, 10)
        score += lang_score

        # Vulnerable group protection (10% weight)
        score += vulnerable_coverage * 10

        # Cultural dimensions (8% weight)
        total_dimensions = len(CulturalDimension)
        cultural_coverage = len(cultural_dimensions) / total_dimensions
        score += cultural_coverage * 8

        # Demographic representation (7% weight)
        if demographic_representation:
            avg_representation = sum(demographic_representation.values()) / len(demographic_representation)
            score += (avg_representation / 100) * 7

        # Benefit analysis (3% weight)
        if has_benefit_analysis:
            score += 3

        # Barrier mitigation (2% weight)
        if has_barrier_mitigation:
            score += 2

        return round(min(score, 100.0), 2)

    def get_required_accessibility(self) -> Dict[str, List[str]]:
        """Get required accessibility features by category."""
        return self.required_accessibility

    def get_vulnerable_groups(self) -> List[str]:
        """Get list of vulnerable user groups to consider."""
        return self.vulnerable_groups
