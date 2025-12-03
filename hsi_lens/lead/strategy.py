"""
AI Strategy Pillar: Aligning Growth With Business Reality

Ensures AI is deployed not because it is technically possible but because
it is economically viable, operationally controlled, systemically safe,
and aligned with long-horizon mission.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

from hsi_lens.core.models import AISystem, RiskLevel


class BusinessAlignment(str, Enum):
    """Business alignment categories."""
    STRATEGIC_FIT = "strategic_fit"
    COMPETITIVE_ADVANTAGE = "competitive_advantage"
    MARKET_DEMAND = "market_demand"
    RESOURCE_AVAILABILITY = "resource_availability"
    RISK_TOLERANCE = "risk_tolerance"


class TechnicalReadiness(str, Enum):
    """Technical readiness categories."""
    DATA_QUALITY = "data_quality"
    INFRASTRUCTURE = "infrastructure"
    TEAM_CAPABILITY = "team_capability"
    INTEGRATION = "integration"
    SECURITY = "security"


class ScalingReadiness(str, Enum):
    """Scaling readiness factors."""
    PERFORMANCE_UNDER_LOAD = "performance_under_load"
    COST_AT_SCALE = "cost_at_scale"
    GEOGRAPHIC_EXPANSION = "geographic_expansion"
    USER_BASE_GROWTH = "user_base_growth"
    OPERATIONAL_CAPACITY = "operational_capacity"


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
    business_alignment_score: float = Field(
        default=0.0,
        ge=0,
        le=100,
        description="Business alignment score"
    )
    technical_readiness_score: float = Field(
        default=0.0,
        ge=0,
        le=100,
        description="Technical readiness score"
    )
    scaling_readiness_score: float = Field(
        default=0.0,
        ge=0,
        le=100,
        description="Scaling readiness score"
    )
    roi_risk_ratio: Optional[float] = Field(
        None,
        description="ROI to risk ratio (higher is better)"
    )
    has_sustainable_economics: bool = Field(
        default=False,
        description="Economics are sustainable at scale"
    )
    has_technical_capability: bool = Field(
        default=False,
        description="Team has required technical capability"
    )
    has_scaling_plan: bool = Field(
        default=False,
        description="Scaling plan is defined and validated"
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
        controls: Optional[List[StrategicControl]] = None,
        business_alignment_factors: Optional[Dict[BusinessAlignment, bool]] = None,
        technical_readiness_factors: Optional[Dict[TechnicalReadiness, bool]] = None,
        scaling_readiness_factors: Optional[Dict[ScalingReadiness, bool]] = None,
        estimated_roi: Optional[float] = None,
        risk_exposure: Optional[float] = None,
        has_sustainable_economics: bool = False,
        has_technical_capability: bool = False,
        has_scaling_plan: bool = False,
    ) -> AIStrategyAssessment:
        """
        Validate AI Strategy requirements for an AI system.

        Args:
            system: AI system to validate
            controls: Strategic controls in place
            business_alignment_factors: Business alignment assessment
            technical_readiness_factors: Technical readiness assessment
            scaling_readiness_factors: Scaling readiness assessment
            estimated_roi: Estimated return on investment
            risk_exposure: Estimated risk exposure
            has_sustainable_economics: Economics sustainable at scale
            has_technical_capability: Team has technical capability
            has_scaling_plan: Scaling plan defined

        Returns:
            AI Strategy assessment result
        """
        issues: List[str] = []
        controls = controls or []
        business_alignment_factors = business_alignment_factors or {}
        technical_readiness_factors = technical_readiness_factors or {}
        scaling_readiness_factors = scaling_readiness_factors or {}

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

        # Check economic sustainability
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not has_sustainable_economics:
                issues.append("High-risk system requires proven economic sustainability")

        # Check scalability for production systems
        if system.deployment_stage == "production":
            if not scalability:
                issues.append("Production system lacks scalability controls")
            if not has_scaling_plan:
                issues.append("Production system lacks formal scaling plan")

        # Check maintenance controls
        if not maintenance:
            issues.append("No maintenance controls defined")

        # Check alignment controls
        if not alignment:
            issues.append("No mission alignment assessment performed")

        # Check business alignment
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if not business_alignment_factors:
                issues.append("High-risk system requires business alignment assessment")
            else:
                aligned_factors = sum(1 for v in business_alignment_factors.values() if v)
                if aligned_factors < 3:
                    issues.append(f"Insufficient business alignment: only {aligned_factors}/5 factors met")

        # Check technical readiness
        if not technical_readiness_factors:
            issues.append("No technical readiness assessment performed")
        elif not has_technical_capability:
            issues.append("Team technical capability not validated")

        # Check ROI vs risk
        roi_risk_ratio = None
        if estimated_roi is not None and risk_exposure is not None and risk_exposure > 0:
            roi_risk_ratio = estimated_roi / risk_exposure
            if roi_risk_ratio < 1.0:
                issues.append(f"ROI/Risk ratio ({roi_risk_ratio:.2f}) indicates risk exceeds return")

        # High-risk systems need comprehensive strategy
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            total_controls = len(cost) + len(scalability) + len(maintenance) + len(alignment)
            if total_controls < 8:
                issues.append("High-risk system needs at least 8 strategic controls")

        # Calculate component scores
        business_alignment_score = self._calculate_business_alignment_score(business_alignment_factors)
        technical_readiness_score = self._calculate_technical_readiness_score(
            technical_readiness_factors,
            has_technical_capability
        )
        scaling_readiness_score = self._calculate_scaling_readiness_score(
            scaling_readiness_factors,
            has_scaling_plan
        )

        # Calculate overall score
        score = self._calculate_score(
            cost_controls=cost,
            scalability_controls=scalability,
            maintenance_controls=maintenance,
            alignment_controls=alignment,
            business_alignment_score=business_alignment_score,
            technical_readiness_score=technical_readiness_score,
            scaling_readiness_score=scaling_readiness_score,
            has_sustainable_economics=has_sustainable_economics,
            roi_risk_ratio=roi_risk_ratio,
        )

        return AIStrategyAssessment(
            cost_controls=cost,
            scalability_controls=scalability,
            maintenance_controls=maintenance,
            alignment_controls=alignment,
            business_alignment_score=business_alignment_score,
            technical_readiness_score=technical_readiness_score,
            scaling_readiness_score=scaling_readiness_score,
            roi_risk_ratio=roi_risk_ratio,
            has_sustainable_economics=has_sustainable_economics,
            has_technical_capability=has_technical_capability,
            has_scaling_plan=has_scaling_plan,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        cost_controls: List[StrategicControl],
        scalability_controls: List[StrategicControl],
        maintenance_controls: List[StrategicControl],
        alignment_controls: List[StrategicControl],
        business_alignment_score: float,
        technical_readiness_score: float,
        scaling_readiness_score: float,
        has_sustainable_economics: bool,
        roi_risk_ratio: Optional[float],
    ) -> float:
        """Calculate comprehensive strategy score."""
        score = 0.0

        # Cost controls (20% weight)
        score += self._score_control_area(cost_controls, self.required_controls["cost"]) * 0.20

        # Scalability controls (15% weight)
        score += self._score_control_area(scalability_controls, self.required_controls["scalability"]) * 0.15

        # Maintenance controls (15% weight)
        score += self._score_control_area(maintenance_controls, self.required_controls["maintenance"]) * 0.15

        # Alignment controls (15% weight)
        score += self._score_control_area(alignment_controls, self.required_controls["alignment"]) * 0.15

        # Business alignment (15% weight)
        score += business_alignment_score * 0.15

        # Technical readiness (10% weight)
        score += technical_readiness_score * 0.10

        # Scaling readiness (5% weight)
        score += scaling_readiness_score * 0.05

        # Economic sustainability bonus (3%)
        if has_sustainable_economics:
            score += 3

        # ROI/Risk ratio bonus (2%)
        if roi_risk_ratio is not None and roi_risk_ratio >= 2.0:
            score += 2

        return round(min(score, 100.0), 2)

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

    def _calculate_business_alignment_score(
        self,
        factors: Dict[BusinessAlignment, bool]
    ) -> float:
        """Calculate business alignment score from factors."""
        if not factors:
            return 0.0

        met_factors = sum(1 for v in factors.values() if v)
        total_factors = len(BusinessAlignment)

        return (met_factors / total_factors) * 100

    def _calculate_technical_readiness_score(
        self,
        factors: Dict[TechnicalReadiness, bool],
        has_capability: bool
    ) -> float:
        """Calculate technical readiness score."""
        if not factors:
            return 0.0

        met_factors = sum(1 for v in factors.values() if v)
        total_factors = len(TechnicalReadiness)

        base_score = (met_factors / total_factors) * 80

        # Bonus for validated capability
        capability_bonus = 20 if has_capability else 0

        return min(base_score + capability_bonus, 100.0)

    def _calculate_scaling_readiness_score(
        self,
        factors: Dict[ScalingReadiness, bool],
        has_plan: bool
    ) -> float:
        """Calculate scaling readiness score."""
        if not factors:
            return 0.0

        met_factors = sum(1 for v in factors.values() if v)
        total_factors = len(ScalingReadiness)

        base_score = (met_factors / total_factors) * 70

        # Bonus for formal plan
        plan_bonus = 30 if has_plan else 0

        return min(base_score + plan_bonus, 100.0)
