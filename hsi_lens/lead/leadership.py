"""
Leadership Pillar: Accountability When AI Acts

Ensures that real people—not systems—own the outcomes of AI decisions.
Defines who is accountable for safety, financial exposure, psychological impact,
and legal and reputational risk.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class AccountabilityMapping(BaseModel):
    """Mapping of accountability for AI system decisions."""
    role: str = Field(..., description="Role responsible (e.g., CTO, AI Ethics Lead)")
    responsibility: str = Field(..., description="Specific responsibility area")
    escalation_path: List[str] = Field(..., description="Escalation chain")
    authority_level: str = Field(
        ...,
        description="Authority level: approve, review, consult, inform"
    )


class LeadershipAssessment(BaseModel):
    """Leadership pillar assessment result."""
    has_clear_ownership: bool = Field(..., description="Clear ownership defined")
    has_escalation_path: bool = Field(..., description="Escalation path exists")
    has_kill_switch_authority: bool = Field(..., description="Kill switch authority defined")
    accountability_mappings: List[AccountabilityMapping] = Field(
        default_factory=list,
        description="Accountability mappings"
    )
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Leadership score")


class LeadershipValidator:
    """
    Validates Leadership pillar requirements.

    Ensures AI systems have clear human accountability and oversight.
    """

    def __init__(self):
        """Initialize Leadership validator."""
        self.required_roles_by_risk = {
            RiskLevel.CRITICAL: ["Founder", "CTO", "AI Ethics Lead", "Legal"],
            RiskLevel.HIGH: ["CTO", "AI Ethics Lead"],
            RiskLevel.MEDIUM: ["CTO", "Product Lead"],
            RiskLevel.LOW: ["Product Lead"],
        }

    def validate(
        self,
        system: AISystem,
        accountability_mappings: Optional[List[AccountabilityMapping]] = None
    ) -> LeadershipAssessment:
        """
        Validate Leadership requirements for an AI system.

        Args:
            system: AI system to validate
            accountability_mappings: Defined accountability mappings

        Returns:
            Leadership assessment result
        """
        issues: List[str] = []
        mappings = accountability_mappings or []

        # Check if ownership is defined
        has_ownership = len(mappings) > 0
        if not has_ownership:
            issues.append("No accountability mappings defined")

        # Check if required roles are mapped
        required_roles = self.required_roles_by_risk.get(system.risk_level, [])
        mapped_roles = {m.role for m in mappings}
        missing_roles = set(required_roles) - mapped_roles

        if missing_roles:
            issues.append(f"Missing required roles: {', '.join(missing_roles)}")

        # Check escalation paths
        has_escalation = all(len(m.escalation_path) > 0 for m in mappings)
        if not has_escalation and mappings:
            issues.append("Some roles lack escalation paths")

        # Check kill switch authority for high-risk systems
        has_kill_switch = False
        if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            kill_switch_roles = [
                m for m in mappings
                if "kill" in m.responsibility.lower() or "shutdown" in m.responsibility.lower()
            ]
            has_kill_switch = len(kill_switch_roles) > 0

            if not has_kill_switch:
                issues.append("High-risk system lacks defined kill switch authority")

        # Calculate score
        score = self._calculate_score(
            has_ownership=has_ownership,
            has_all_required_roles=len(missing_roles) == 0,
            has_escalation=has_escalation,
            has_kill_switch=has_kill_switch or system.risk_level not in [RiskLevel.CRITICAL, RiskLevel.HIGH],
        )

        return LeadershipAssessment(
            has_clear_ownership=has_ownership,
            has_escalation_path=has_escalation,
            has_kill_switch_authority=has_kill_switch,
            accountability_mappings=mappings,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        has_ownership: bool,
        has_all_required_roles: bool,
        has_escalation: bool,
        has_kill_switch: bool
    ) -> float:
        """Calculate leadership score."""
        score = 0.0

        if has_ownership:
            score += 30
        if has_all_required_roles:
            score += 30
        if has_escalation:
            score += 20
        if has_kill_switch:
            score += 20

        return round(score, 2)

    def get_required_roles(self, system: AISystem) -> List[str]:
        """Get required roles for system risk level."""
        return self.required_roles_by_risk.get(system.risk_level, [])
