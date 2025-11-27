"""
AI Strategy Pillar: Aligning Growth With Business Reality

Ensures AI is deployed not because it is technically possible but because
it is economically viable, operationally controlled, systemically safe,
and aligned with long-horizon mission.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class StrategicControl(BaseModel):
    """Strategic control or requirement."""
    area: str = Field(..., description="Control area (cost, scalability, maintenance, etc.)")
    requirement: str = Field(..., description="Specific requirement")
    status: str = Field(..., description="Status: met, partial, not_met")
    notes: str = Field(default="", description="Additional notes")


class AIStrategyAssessment(BaseModel):
    """AI Strategy pillar assessment result."""
    cost_controls: List[StrategicControl] = Field(
        default_factory=list,
        description="Cost management controls"
    )
    scalability_controls: List[StrategicControl] = Field(
        default_factory=list,
        description="Scalability controls"
    )
    maintenance_controls: List[StrategicControl] = Field(
        default_factory=list,
        description="Maintenance and sustainability controls"
    )
    alignment_controls: List[StrategicControl] = Field(
        default_factory=list,
        description="Mission alignment controls"
    )
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Strategy score")


class AIStrategyValidator:
    """
    Validates AI Strategy pillar requirements.

    Ensures AI deployment is strategically sound and sustainable.
    """

    def __init__(self):
        """Initialize AI Strategy validator."""
        self.required_controls = {
            "cost": [
                "predictable_pricing_model",
                "budget_monitoring",
                "cost_spike_alerts",
                "rate_limiting",
            ],
            "scalability": [
                "load_testing",
                "performance_monitoring",
                "graceful_degradation",
                "capacity_planning",
            ],
            "maintenance": [
                "knowledge_base_updates",
                "model_monitoring",
                "drift_detection",
                "documentation",
            ],
            "alignment": [
                "mission_alignment_check",
                "stakeholder_value",
                "risk_reward_analysis",
            ],
        }

    def validate(
        self,
        system: AISystem,
        controls: Optional[List[StrategicControl]] = None
    ) -> AIStrategyAssessment:
        """
        Validate AI Strategy requirements for an AI system.

        Args:
            system: AI system to validate
            controls: Strategic controls in place

        Returns:
            AI Strategy assessment result
        """
        issues: List[str] = []
        controls = controls or []

        # Categorize controls
        cost = [c for c in controls if c.area == "cost"]
        scalability = [c for c in controls if c.area == "scalability"]
        maintenance = [c for c in controls if c.area == "maintenance"]
        alignment = [c for c in controls if c.area == "alignment"]

        # Check cost controls (critical for all systems)
        if not cost:
            issues.append("No cost management controls defined")
        else:
            unmet_cost = [c for c in cost if c.status == "not_met"]
            if unmet_cost:
                issues.append(f"Unmet cost controls: {len(unmet_cost)}")

        # Check scalability for production systems
        if system.deployment_stage == "production":
            if not scalability:
                issues.append("Production system lacks scalability controls")

        # Check maintenance controls
        if not maintenance:
            issues.append("No maintenance controls defined")

        # Check alignment controls
        if not alignment:
            issues.append("No mission alignment assessment performed")

        # High-risk systems need comprehensive strategy
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            total_controls = len(cost) + len(scalability) + len(maintenance) + len(alignment)
            if total_controls < 8:
                issues.append("High-risk system needs at least 8 strategic controls")

        # Calculate score
        score = self._calculate_score(
            cost_controls=cost,
            scalability_controls=scalability,
            maintenance_controls=maintenance,
            alignment_controls=alignment,
        )

        return AIStrategyAssessment(
            cost_controls=cost,
            scalability_controls=scalability,
            maintenance_controls=maintenance,
            alignment_controls=alignment,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        cost_controls: List[StrategicControl],
        scalability_controls: List[StrategicControl],
        maintenance_controls: List[StrategicControl],
        alignment_controls: List[StrategicControl],
    ) -> float:
        """Calculate strategy score."""
        score = 0.0

        # Cost controls (30% weight)
        score += self._score_control_area(cost_controls, self.required_controls["cost"]) * 0.30

        # Scalability controls (25% weight)
        score += self._score_control_area(scalability_controls, self.required_controls["scalability"]) * 0.25

        # Maintenance controls (25% weight)
        score += self._score_control_area(maintenance_controls, self.required_controls["maintenance"]) * 0.25

        # Alignment controls (20% weight)
        score += self._score_control_area(alignment_controls, self.required_controls["alignment"]) * 0.20

        return round(score, 2)

    def _score_control_area(self, controls: List[StrategicControl], required: List[str]) -> float:
        """Score a control area out of 100."""
        if not controls:
            return 0.0

        # Check coverage of required controls
        control_reqs = {c.requirement for c in controls}
        covered = len([r for r in required if any(r in cr for cr in control_reqs)])
        coverage_score = (covered / len(required)) * 50 if required else 0

        # Check implementation status
        met = len([c for c in controls if c.status == "met"])
        partial = len([c for c in controls if c.status == "partial"])
        implementation_score = ((met + partial * 0.5) / len(controls)) * 50 if controls else 0

        return coverage_score + implementation_score

    def get_required_controls(self) -> Dict[str, List[str]]:
        """Get all required strategic controls."""
        return self.required_controls
