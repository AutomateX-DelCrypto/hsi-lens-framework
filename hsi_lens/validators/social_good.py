"""
Social Good Validator.

Validates that AI systems benefit communities, protect vulnerable populations,
and prevent harm at societal scale. Ensures alignment with global standards
(UNESCO, OECD, ESG).
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class CommunityImpact(BaseModel):
    """Community impact assessment."""
    community: str = Field(..., description="Affected community or group")
    impact_type: str = Field(..., description="Impact type: positive, negative, neutral")
    description: str = Field(..., description="Impact description")
    mitigation: str = Field(default="", description="Mitigation strategy if negative")


class VulnerableProtection(BaseModel):
    """Protection for vulnerable populations."""
    group: str = Field(..., description="Vulnerable group (elderly, children, low-income, etc.)")
    protection: str = Field(..., description="Protection mechanism")
    implemented: bool = Field(..., description="Implementation status")


class StandardAlignment(BaseModel):
    """Alignment with global standards."""
    standard: str = Field(..., description="Standard name (UNESCO, OECD, ESG, etc.)")
    principle: str = Field(..., description="Specific principle")
    compliant: bool = Field(..., description="Compliance status")
    evidence: str = Field(default="", description="Evidence of compliance")


class SocialGoodAssessment(BaseModel):
    """Social Good pillar assessment result."""
    community_impacts: List[CommunityImpact] = Field(
        default_factory=list,
        description="Community impact assessments"
    )
    vulnerable_protections: List[VulnerableProtection] = Field(
        default_factory=list,
        description="Vulnerable population protections"
    )
    standard_alignments: List[StandardAlignment] = Field(
        default_factory=list,
        description="Global standard alignments"
    )
    equity_analysis: bool = Field(default=False, description="Equity analysis conducted")
    stakeholder_engagement: bool = Field(default=False, description="Stakeholder engagement done")
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    score: float = Field(default=0.0, ge=0, le=100, description="Social Good score")


class SocialGoodValidator:
    """
    Validates Social Good pillar requirements.

    Ensures AI systems contribute positively to society.
    """

    def __init__(self):
        """Initialize Social Good validator."""
        self.required_standards = [
            "UNESCO - Human Rights",
            "OECD - Transparency",
            "OECD - Fairness",
            "ESG - Social Impact",
        ]

        self.vulnerable_groups = [
            "children",
            "elderly",
            "low_income",
            "disabled",
            "minorities",
            "refugees",
        ]

    def validate(
        self,
        system: AISystem,
        community_impacts: Optional[List[CommunityImpact]] = None,
        vulnerable_protections: Optional[List[VulnerableProtection]] = None,
        standard_alignments: Optional[List[StandardAlignment]] = None,
        equity_analysis: bool = False,
        stakeholder_engagement: bool = False,
    ) -> SocialGoodAssessment:
        """
        Validate Social Good requirements for an AI system.

        Args:
            system: AI system to validate
            community_impacts: Community impact assessments
            vulnerable_protections: Vulnerable population protections
            standard_alignments: Global standard alignments
            equity_analysis: Whether equity analysis was conducted
            stakeholder_engagement: Whether stakeholder engagement occurred

        Returns:
            Social Good assessment result
        """
        issues: List[str] = []
        community_impacts = community_impacts or []
        vulnerable_protections = vulnerable_protections or []
        standard_alignments = standard_alignments or []

        # Check community impact assessment
        if not community_impacts:
            issues.append("No community impact assessment conducted")
        else:
            negative_impacts = [c for c in community_impacts if c.impact_type == "negative"]
            unmitigated = [c for c in negative_impacts if not c.mitigation]
            if unmitigated:
                issues.append(f"Negative impacts without mitigation: {len(unmitigated)}")

        # Check vulnerable population protections
        protected_groups = {p.group for p in vulnerable_protections if p.implemented}
        coverage = len(protected_groups) / len(self.vulnerable_groups)

        if coverage < 0.3:
            issues.append("Insufficient vulnerable population protections")

        # Check standard alignments
        aligned_standards = {s.standard for s in standard_alignments if s.compliant}
        missing_standards = [r for r in self.required_standards if r not in aligned_standards]

        if missing_standards:
            issues.append(f"Missing required standard alignments: {', '.join(missing_standards)}")

        # Check equity analysis
        if not equity_analysis:
            issues.append("No equity analysis conducted")

        # Check stakeholder engagement
        if not stakeholder_engagement and system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            issues.append("High-risk system requires stakeholder engagement")

        # Calculate score
        score = self._calculate_score(
            community_impacts=community_impacts,
            vulnerable_protections=vulnerable_protections,
            standard_alignments=standard_alignments,
            equity_analysis=equity_analysis,
            stakeholder_engagement=stakeholder_engagement,
        )

        return SocialGoodAssessment(
            community_impacts=community_impacts,
            vulnerable_protections=vulnerable_protections,
            standard_alignments=standard_alignments,
            equity_analysis=equity_analysis,
            stakeholder_engagement=stakeholder_engagement,
            issues=issues,
            score=score
        )

    def _calculate_score(
        self,
        community_impacts: List[CommunityImpact],
        vulnerable_protections: List[VulnerableProtection],
        standard_alignments: List[StandardAlignment],
        equity_analysis: bool,
        stakeholder_engagement: bool,
    ) -> float:
        """Calculate Social Good score."""
        score = 0.0

        # Community impact assessment (25% weight)
        if community_impacts:
            positive = len([c for c in community_impacts if c.impact_type == "positive"])
            negative = len([c for c in community_impacts if c.impact_type == "negative"])
            mitigated = len([
                c for c in community_impacts
                if c.impact_type == "negative" and c.mitigation
            ])

            # More positive impact = higher score, mitigated negatives are okay
            net_positive = positive - (negative - mitigated)
            impact_score = min(max(net_positive / max(len(community_impacts), 1), 0), 1)
            score += impact_score * 25

        # Vulnerable protections (25% weight)
        if vulnerable_protections:
            implemented = [p for p in vulnerable_protections if p.implemented]
            protection_rate = len(implemented) / len(vulnerable_protections)
            score += protection_rate * 25

        # Standard alignments (25% weight)
        if standard_alignments:
            compliant = [s for s in standard_alignments if s.compliant]
            compliance_rate = len(compliant) / len(standard_alignments)
            score += compliance_rate * 25

        # Equity analysis (12.5% weight)
        if equity_analysis:
            score += 12.5

        # Stakeholder engagement (12.5% weight)
        if stakeholder_engagement:
            score += 12.5

        return round(score, 2)

    def get_required_standards(self) -> List[str]:
        """Get required global standards."""
        return self.required_standards

    def get_vulnerable_groups(self) -> List[str]:
        """Get vulnerable groups to consider."""
        return self.vulnerable_groups
