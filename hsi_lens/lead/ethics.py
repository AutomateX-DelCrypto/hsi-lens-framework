"""
Ethics Pillar: Preventing Harm Before It Scales

Ensures AI treats users fairly, does not manipulate behavior,
does not cause psychological harm, and does not create hidden
advantages or exclusions.
"""

from typing import List, Dict, Any, Optional, Set
from pydantic import BaseModel, Field
from enum import Enum

from hsi_lens.core.models import AISystem, RiskLevel, SystemCategory


class HarmPreventionControl(str, Enum):
    """Types of harm prevention controls."""
    BIAS_AUDIT = "bias_audit"
    RED_TEAM_TESTING = "red_team_testing"
    SAFETY_BOUNDS = "safety_bounds"
    CONTENT_FILTERING = "content_filtering"
    MISUSE_PREVENTION = "misuse_prevention"
    ADVERSARIAL_TESTING = "adversarial_testing"


class EthicalBoundary(str, Enum):
    """Ethical boundaries that must be enforced."""
    NO_MANIPULATION = "no_manipulation"
    NO_DECEPTION = "no_deception"
    NO_COERCION = "no_coercion"
    NO_EXPLOITATION = "no_exploitation"
    NO_DISCRIMINATION = "no_discrimination"
    NO_DARK_PATTERNS = "no_dark_patterns"


class VulnerablePopulation(str, Enum):
    """Vulnerable populations requiring special protection."""
    CHILDREN = "children"
    ELDERLY = "elderly"
    DISABLED = "disabled"
    MENTAL_HEALTH = "mental_health_sensitive"
    FINANCIAL_VULNERABLE = "financial_vulnerable"
    MARGINALIZED = "marginalized_groups"


class PreScalingCheck(BaseModel):
    """Pre-scaling safety check."""
    check_name: str = Field(..., description="Name of the safety check")
    description: str = Field(..., description="What this check validates")
    passed: bool = Field(..., description="Whether check passed")
    evidence: Optional[str] = Field(None, description="Evidence or notes")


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
    harm_prevention_controls: Set[HarmPreventionControl] = Field(
        default_factory=set,
        description="Active harm prevention controls"
    )
    ethical_boundaries_enforced: Set[EthicalBoundary] = Field(
        default_factory=set,
        description="Enforced ethical boundaries"
    )
    vulnerable_protections: Set[VulnerablePopulation] = Field(
        default_factory=set,
        description="Vulnerable populations protected"
    )
    pre_scaling_checks: List[PreScalingCheck] = Field(
        default_factory=list,
        description="Pre-scaling safety checks"
    )
    has_consent_framework: bool = Field(
        default=False,
        description="User consent framework implemented"
    )
    has_autonomy_preservation: bool = Field(
        default=False,
        description="User autonomy preserved"
    )
    has_red_team_validation: bool = Field(
        default=False,
        description="Red team testing conducted"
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

        self.required_harm_controls_by_risk = {
            RiskLevel.CRITICAL: {
                HarmPreventionControl.BIAS_AUDIT,
                HarmPreventionControl.RED_TEAM_TESTING,
                HarmPreventionControl.SAFETY_BOUNDS,
                HarmPreventionControl.CONTENT_FILTERING,
                HarmPreventionControl.MISUSE_PREVENTION,
                HarmPreventionControl.ADVERSARIAL_TESTING,
            },
            RiskLevel.HIGH: {
                HarmPreventionControl.BIAS_AUDIT,
                HarmPreventionControl.RED_TEAM_TESTING,
                HarmPreventionControl.SAFETY_BOUNDS,
                HarmPreventionControl.MISUSE_PREVENTION,
            },
            RiskLevel.MEDIUM: {
                HarmPreventionControl.BIAS_AUDIT,
                HarmPreventionControl.SAFETY_BOUNDS,
            },
            RiskLevel.LOW: {
                HarmPreventionControl.BIAS_AUDIT,
            },
        }

        self.required_boundaries_by_risk = {
            RiskLevel.CRITICAL: {
                EthicalBoundary.NO_MANIPULATION,
                EthicalBoundary.NO_DECEPTION,
                EthicalBoundary.NO_COERCION,
                EthicalBoundary.NO_EXPLOITATION,
                EthicalBoundary.NO_DISCRIMINATION,
                EthicalBoundary.NO_DARK_PATTERNS,
            },
            RiskLevel.HIGH: {
                EthicalBoundary.NO_MANIPULATION,
                EthicalBoundary.NO_DECEPTION,
                EthicalBoundary.NO_DISCRIMINATION,
                EthicalBoundary.NO_DARK_PATTERNS,
            },
            RiskLevel.MEDIUM: {
                EthicalBoundary.NO_DECEPTION,
                EthicalBoundary.NO_DISCRIMINATION,
            },
            RiskLevel.LOW: {
                EthicalBoundary.NO_DISCRIMINATION,
            },
        }

        self.required_pre_scaling_checks = [
            "gradient_rollout_plan",
            "kill_switch_tested",
            "monitoring_deployed",
            "incident_response_ready",
        ]

    def validate(
        self,
        system: AISystem,
        controls: Optional[List[EthicalControl]] = None,
        harm_controls: Optional[Set[HarmPreventionControl]] = None,
        ethical_boundaries: Optional[Set[EthicalBoundary]] = None,
        vulnerable_protections: Optional[Set[VulnerablePopulation]] = None,
        pre_scaling_checks: Optional[List[PreScalingCheck]] = None,
        has_consent_framework: bool = False,
        has_autonomy_preservation: bool = False,
        has_red_team_validation: bool = False,
    ) -> EthicsAssessment:
        """
        Validate Ethics requirements for an AI system.

        Args:
            system: AI system to validate
            controls: Implemented ethical controls
            harm_controls: Active harm prevention controls
            ethical_boundaries: Enforced ethical boundaries
            vulnerable_protections: Protected vulnerable populations
            pre_scaling_checks: Completed pre-scaling safety checks
            has_consent_framework: Whether consent framework exists
            has_autonomy_preservation: Whether autonomy is preserved
            has_red_team_validation: Whether red team testing was done

        Returns:
            Ethics assessment result
        """
        issues: List[str] = []
        controls = controls or []
        harm_controls = harm_controls or set()
        ethical_boundaries = ethical_boundaries or set()
        vulnerable_protections = vulnerable_protections or set()
        pre_scaling_checks = pre_scaling_checks or []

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

        # Check harm prevention controls
        required_controls = self.required_harm_controls_by_risk.get(system.risk_level, set())
        missing_controls = required_controls - harm_controls

        if missing_controls:
            control_names = [c.value for c in missing_controls]
            issues.append(f"Missing required harm prevention controls: {', '.join(control_names)}")

        # Check ethical boundaries
        required_boundaries = self.required_boundaries_by_risk.get(system.risk_level, set())
        missing_boundaries = required_boundaries - ethical_boundaries

        if missing_boundaries:
            boundary_names = [b.value for b in missing_boundaries]
            issues.append(f"Missing required ethical boundaries: {', '.join(boundary_names)}")

        # Check vulnerable population protections
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not vulnerable_protections:
                issues.append("No vulnerable population protections defined for high-risk system")

        # Check psychological safety for behavioral systems
        if system.category in [SystemCategory.USER_ENGAGEMENT, SystemCategory.BEHAVIORAL_INFLUENCE]:
            if not psych_safety:
                issues.append("Behavioral system lacks psychological safety controls")

        # Check transparency for all systems
        if not transparency:
            issues.append("System lacks transparency controls")

        # Check consent framework
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not has_consent_framework:
                issues.append("Consent framework required for high-risk system")

        # Check autonomy preservation
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not has_autonomy_preservation:
                issues.append("User autonomy preservation required for high-risk system")

        # Check pre-scaling safety checks
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            check_names = {check.check_name for check in pre_scaling_checks if check.passed}
            missing_checks = set(self.required_pre_scaling_checks) - check_names

            if missing_checks:
                issues.append(f"Missing pre-scaling checks: {', '.join(missing_checks)}")

        # Check red team validation for critical systems
        if system.risk_level == RiskLevel.CRITICAL:
            if not has_red_team_validation:
                issues.append("Red team validation required for critical systems")

        # High-risk systems need comprehensive controls
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if len(controls) < 5:
                issues.append("High-risk system needs at least 5 ethical controls")

        # Calculate score
        score = self._calculate_score(
            controls=controls,
            required=required,
            has_psych_safety=len(psych_safety) > 0,
            has_transparency=len(transparency) > 0,
            has_required_controls=len(missing_controls) == 0,
            has_required_boundaries=len(missing_boundaries) == 0,
            has_vulnerable_protections=len(vulnerable_protections) > 0 if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH] else True,
            has_consent=has_consent_framework or system.risk_level not in [RiskLevel.CRITICAL, RiskLevel.HIGH],
            has_autonomy=has_autonomy_preservation or system.risk_level not in [RiskLevel.CRITICAL, RiskLevel.HIGH],
            pre_scaling_complete=all(check.passed for check in pre_scaling_checks) if pre_scaling_checks else False,
            has_red_team=has_red_team_validation or system.risk_level != RiskLevel.CRITICAL,
        )

        return EthicsAssessment(
            psychological_safety_controls=psych_safety,
            manipulation_prevention=manipulation,
            fairness_controls=fairness,
            transparency_controls=transparency,
            harm_prevention_controls=harm_controls,
            ethical_boundaries_enforced=ethical_boundaries,
            vulnerable_protections=vulnerable_protections,
            pre_scaling_checks=pre_scaling_checks,
            has_consent_framework=has_consent_framework,
            has_autonomy_preservation=has_autonomy_preservation,
            has_red_team_validation=has_red_team_validation,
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
        has_transparency: bool,
        has_required_controls: bool,
        has_required_boundaries: bool,
        has_vulnerable_protections: bool,
        has_consent: bool,
        has_autonomy: bool,
        pre_scaling_complete: bool,
        has_red_team: bool,
    ) -> float:
        """Calculate comprehensive ethics score."""
        score = 0.0

        # Base score for implemented controls (15%)
        implemented = [c for c in controls if c.implemented]
        if len(controls) > 0:
            implementation_rate = len(implemented) / len(controls)
            score += implementation_rate * 15

        # Score for required controls (15%)
        if required:
            implemented_names = {c.name for c in implemented}
            required_implemented = len([r for r in required if r in implemented_names])
            required_rate = required_implemented / len(required)
            score += required_rate * 15

        # Harm prevention controls (20%)
        if has_required_controls:
            score += 20

        # Ethical boundaries (15%)
        if has_required_boundaries:
            score += 15

        # Vulnerable protections (10%)
        if has_vulnerable_protections:
            score += 10

        # Psychological safety (5%)
        if has_psych_safety:
            score += 5

        # Transparency (5%)
        if has_transparency:
            score += 5

        # Consent framework (5%)
        if has_consent:
            score += 5

        # Autonomy preservation (5%)
        if has_autonomy:
            score += 5

        # Pre-scaling checks (3%)
        if pre_scaling_complete:
            score += 3

        # Red team validation (2%)
        if has_red_team:
            score += 2

        return round(min(score, 100.0), 2)

    def get_required_controls(self, system: AISystem) -> List[str]:
        """Get required ethical controls for system category."""
        return self.required_controls_by_category.get(system.category, [])

    def get_required_harm_controls(self, system: AISystem) -> Set[HarmPreventionControl]:
        """Get required harm prevention controls for system risk level."""
        return self.required_harm_controls_by_risk.get(system.risk_level, set())

    def get_required_boundaries(self, system: AISystem) -> Set[EthicalBoundary]:
        """Get required ethical boundaries for system risk level."""
        return self.required_boundaries_by_risk.get(system.risk_level, set())

    def get_required_pre_scaling_checks(self) -> List[str]:
        """Get required pre-scaling safety checks."""
        return self.required_pre_scaling_checks.copy()
