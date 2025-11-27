"""
Intergenerational Validator.

Validates that AI systems consider long-term consequences across generations.
Checks for century-long thinking, environmental sustainability, systemic risk
evaluation, and legacy stewardship.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class LongTermConsequence(BaseModel):
    """Long-term consequence assessment."""
    timeframe: str = Field(..., description="Timeframe: 5yr, 10yr, 25yr, 50yr, 100yr")
    consequence: str = Field(..., description="Consequence description")
    severity: str = Field(..., description="Severity: low, medium, high, critical")
    mitigation: str = Field(default="", description="Mitigation strategy")


class SustainabilityMetric(BaseModel):
    """Environmental and compute sustainability metric."""
    metric: str = Field(..., description="Metric name (carbon, compute, resource)")
    value: float = Field(..., description="Current value")
    target: float = Field(..., description="Target value")
    unit: str = Field(..., description="Unit of measurement")
    meets_target: bool = Field(..., description="Whether target is met")


class SystemicRisk(BaseModel):
    """Systemic risk assessment."""
    risk_type: str = Field(..., description="Risk type: cascading, concentration, etc.")
    description: str = Field(..., description="Risk description")
    likelihood: str = Field(..., description="Likelihood: low, medium, high")
    impact: str = Field(..., description="Impact: low, medium, high, critical")
    controls: List[str] = Field(default_factory=list, description="Risk controls")


class IntergenerationalAssessment(BaseModel):
    """Intergenerational Impact pillar assessment result."""
    long_term_consequences: List[LongTermConsequence] = Field(
        default_factory=list,
        description="Long-term consequence assessments"
    )
    sustainability_metrics: List[SustainabilityMetric] = Field(
        default_factory=list,
        description="Sustainability metrics"
    )
    systemic_risks: List[SystemicRisk] = Field(
        default_factory=list,
        description="Systemic risk assessments"
    )
    century_thinking: bool = Field(default=False, description="Century-long thinking applied")
    reversibility: bool = Field(default=False, description="System effects are reversible")
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Intergenerational score")


class IntergenerationalValidator:
    """
    Validates Intergenerational Impact pillar requirements.

    Ensures AI systems consider long-term consequences.
    """

    def __init__(self):
        """Initialize Intergenerational validator."""
        self.required_timeframes = ["5yr", "10yr", "25yr"]
        self.high_risk_timeframes = ["5yr", "10yr", "25yr", "50yr", "100yr"]

        self.required_sustainability_metrics = [
            "carbon_footprint",
            "compute_efficiency",
            "resource_consumption",
        ]

        self.systemic_risk_types = [
            "cascading_failure",
            "single_point_failure",
            "concentration_risk",
            "dependency_risk",
            "amplification_risk",
        ]

    def validate(
        self,
        system: AISystem,
        long_term_consequences: Optional[List[LongTermConsequence]] = None,
        sustainability_metrics: Optional[List[SustainabilityMetric]] = None,
        systemic_risks: Optional[List[SystemicRisk]] = None,
        century_thinking: bool = False,
        reversibility: bool = False,
    ) -> IntergenerationalAssessment:
        """
        Validate Intergenerational Impact requirements for an AI system.

        Args:
            system: AI system to validate
            long_term_consequences: Long-term consequence assessments
            sustainability_metrics: Sustainability metrics
            systemic_risks: Systemic risk assessments
            century_thinking: Whether century-long thinking was applied
            reversibility: Whether system effects are reversible

        Returns:
            Intergenerational assessment result
        """
        issues: List[str] = []
        long_term_consequences = long_term_consequences or []
        sustainability_metrics = sustainability_metrics or []
        systemic_risks = systemic_risks or []

        # Check long-term consequence modeling
        required_frames = (
            self.high_risk_timeframes
            if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]
            else self.required_timeframes
        )

        assessed_timeframes = {c.timeframe for c in long_term_consequences}
        missing_timeframes = set(required_frames) - assessed_timeframes

        if missing_timeframes:
            issues.append(f"Missing timeframe assessments: {', '.join(missing_timeframes)}")

        # Check for unmitigated high-severity consequences
        high_severity = [
            c for c in long_term_consequences
            if c.severity in ["high", "critical"] and not c.mitigation
        ]
        if high_severity:
            issues.append(f"High-severity consequences without mitigation: {len(high_severity)}")

        # Check sustainability metrics
        measured_metrics = {m.metric for m in sustainability_metrics}
        missing_metrics = set(self.required_sustainability_metrics) - measured_metrics

        if missing_metrics:
            issues.append(f"Missing sustainability metrics: {', '.join(missing_metrics)}")

        # Check if sustainability targets are met
        if sustainability_metrics:
            failing_metrics = [m for m in sustainability_metrics if not m.meets_target]
            if failing_metrics:
                issues.append(f"Sustainability targets not met: {len(failing_metrics)}")

        # Check systemic risk assessment
        if not systemic_risks:
            issues.append("No systemic risk assessment conducted")
        else:
            critical_risks = [
                r for r in systemic_risks
                if r.likelihood == "high" and r.impact in ["high", "critical"]
            ]
            uncontrolled_critical = [r for r in critical_risks if not r.controls]

            if uncontrolled_critical:
                issues.append(f"Critical systemic risks without controls: {len(uncontrolled_critical)}")

        # Check century thinking for high-risk systems
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not century_thinking:
                issues.append("High-risk system requires century-long thinking")

        # Check reversibility
        if not reversibility and system.risk_level == RiskLevel.CRITICAL:
            issues.append("Critical system with irreversible effects requires special justification")

        # Calculate score
        score = self._calculate_score(
            long_term_consequences=long_term_consequences,
            required_timeframes=required_frames,
            sustainability_metrics=sustainability_metrics,
            systemic_risks=systemic_risks,
            century_thinking=century_thinking,
            reversibility=reversibility,
        )

        return IntergenerationalAssessment(
            long_term_consequences=long_term_consequences,
            sustainability_metrics=sustainability_metrics,
            systemic_risks=systemic_risks,
            century_thinking=century_thinking,
            reversibility=reversibility,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        long_term_consequences: List[LongTermConsequence],
        required_timeframes: List[str],
        sustainability_metrics: List[SustainabilityMetric],
        systemic_risks: List[SystemicRisk],
        century_thinking: bool,
        reversibility: bool,
    ) -> float:
        """Calculate Intergenerational score."""
        score = 0.0

        # Long-term consequence modeling (30% weight)
        if long_term_consequences:
            assessed_frames = {c.timeframe for c in long_term_consequences}
            coverage = len(assessed_frames & set(required_timeframes)) / len(required_timeframes)

            # Check mitigation of high-severity consequences
            high_severity = [c for c in long_term_consequences if c.severity in ["high", "critical"]]
            if high_severity:
                mitigated = [c for c in high_severity if c.mitigation]
                mitigation_rate = len(mitigated) / len(high_severity)
            else:
                mitigation_rate = 1.0

            consequence_score = (coverage * 0.6 + mitigation_rate * 0.4) * 30
            score += consequence_score

        # Sustainability metrics (25% weight)
        if sustainability_metrics:
            meeting_targets = [m for m in sustainability_metrics if m.meets_target]
            sustainability_rate = len(meeting_targets) / len(sustainability_metrics)
            score += sustainability_rate * 25

        # Systemic risk assessment (25% weight)
        if systemic_risks:
            # Check that high-impact risks have controls
            high_impact = [r for r in systemic_risks if r.impact in ["high", "critical"]]
            if high_impact:
                controlled = [r for r in high_impact if r.controls]
                control_rate = len(controlled) / len(high_impact)
            else:
                control_rate = 1.0

            score += control_rate * 25

        # Century thinking (10% weight)
        if century_thinking:
            score += 10

        # Reversibility (10% weight)
        if reversibility:
            score += 10

        return round(score, 2)

    def get_required_timeframes(self, risk_level: RiskLevel) -> List[str]:
        """Get required timeframes for risk level."""
        if risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            return self.high_risk_timeframes
        return self.required_timeframes

    def get_required_sustainability_metrics(self) -> List[str]:
        """Get required sustainability metrics."""
        return self.required_sustainability_metrics

    def get_systemic_risk_types(self) -> List[str]:
        """Get systemic risk types to consider."""
        return self.systemic_risk_types
