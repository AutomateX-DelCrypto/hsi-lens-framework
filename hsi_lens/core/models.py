"""
Core data models for the HSI-Lens Framework.

This module defines the fundamental data structures used throughout
the framework for AI system representation, risk assessment, and evaluation.
"""

from enum import Enum
from typing import List, Dict, Optional, Any
from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class RiskLevel(str, Enum):
    """AI system risk classification levels."""
    CRITICAL = "critical"  # Affects life, health, or significant financial outcomes
    HIGH = "high"  # Affects user behavior, psychological state, or moderate financial impact
    MEDIUM = "medium"  # Affects user experience or minor financial impact
    LOW = "low"  # Minimal impact on users or outcomes


class SystemCategory(str, Enum):
    """Categories of AI system deployment."""
    USER_ENGAGEMENT = "user_engagement"  # Chatbots, assistants, support systems
    FINANCIAL_AUTOMATION = "financial_automation"  # Payment, rewards, treasury systems
    GENERATIVE_CONTENT = "generative_content"  # Marketing, branding, communications
    DECISION_SUPPORT = "decision_support"  # Analytics, recommendations, insights
    BEHAVIORAL_INFLUENCE = "behavioral_influence"  # Motivation, habit formation, nudging
    DATA_PROCESSING = "data_processing"  # ETL, analysis, classification
    SECURITY = "security"  # Threat detection, monitoring, access control


class AISystem(BaseModel):
    """
    Representation of an AI system to be evaluated.

    Attributes:
        name: Human-readable system name
        description: Detailed description of system purpose and function
        category: System category for risk classification
        risk_level: Assessed or assigned risk level
        stakeholders: List of affected stakeholder groups
        deployment_stage: Current stage (development, beta, production)
        metadata: Additional system-specific information
    """
    name: str = Field(..., description="System name")
    description: str = Field(..., description="System description and purpose")
    category: SystemCategory = Field(..., description="System category")
    risk_level: RiskLevel = Field(..., description="Risk classification")
    stakeholders: List[str] = Field(
        default_factory=list,
        description="Affected stakeholder groups (users, employees, partners, etc.)"
    )
    deployment_stage: str = Field(
        default="development",
        description="Deployment stage: development, beta, production"
    )
    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Additional system metadata"
    )

    @field_validator('deployment_stage')
    @classmethod
    def validate_stage(cls, v: str) -> str:
        """Validate deployment stage."""
        valid_stages = ["development", "beta", "production", "deprecated"]
        if v not in valid_stages:
            raise ValueError(f"deployment_stage must be one of {valid_stages}")
        return v


class HSIScore(BaseModel):
    """
    Complete HSI Lens + LEAD Framework evaluation scores.

    Attributes:
        human_first: Human-First pillar score (0-100)
        social_good: Social Good pillar score (0-100)
        intergenerational: Intergenerational Impact pillar score (0-100)
        leadership: Leadership pillar score (0-100, optional)
        ethics: Ethics pillar score (0-100, optional)
        strategy: AI Strategy pillar score (0-100, optional)
        design: Design with Inclusivity pillar score (0-100, optional)
        overall: Overall weighted score (HSI only, or HSI+LEAD if provided)
    """
    human_first: float = Field(..., ge=0, le=100, description="Human-First score")
    social_good: float = Field(..., ge=0, le=100, description="Social Good score")
    intergenerational: float = Field(..., ge=0, le=100, description="Intergenerational score")

    # LEAD Framework pillars (optional for backward compatibility)
    leadership: Optional[float] = Field(None, ge=0, le=100, description="Leadership score")
    ethics: Optional[float] = Field(None, ge=0, le=100, description="Ethics score")
    strategy: Optional[float] = Field(None, ge=0, le=100, description="AI Strategy score")
    design: Optional[float] = Field(None, ge=0, le=100, description="Design with Inclusivity score")

    overall: float = Field(..., ge=0, le=100, description="Overall score")

    @classmethod
    def calculate_overall(
        cls,
        human_first: float,
        social_good: float,
        intergenerational: float,
        leadership: Optional[float] = None,
        ethics: Optional[float] = None,
        strategy: Optional[float] = None,
        design: Optional[float] = None,
        weights: Optional[Dict[str, float]] = None
    ) -> float:
        """
        Calculate weighted overall score.

        Args:
            human_first: Human-First pillar score
            social_good: Social Good pillar score
            intergenerational: Intergenerational pillar score
            leadership: Leadership pillar score (optional)
            ethics: Ethics pillar score (optional)
            strategy: AI Strategy pillar score (optional)
            design: Design with Inclusivity pillar score (optional)
            weights: Optional custom weights (default: equal weighting)

        Returns:
            Weighted overall score
        """
        # Determine if we're using LEAD framework
        lead_pillars = [leadership, ethics, strategy, design]
        using_lead = any(score is not None for score in lead_pillars)

        if not using_lead:
            # HSI-only scoring (backward compatibility)
            if weights is None:
                weights = {
                    "human_first": 0.40,  # Slightly higher weight on human protection
                    "social_good": 0.35,
                    "intergenerational": 0.25
                }

            overall = (
                human_first * weights.get("human_first", 0.33) +
                social_good * weights.get("social_good", 0.33) +
                intergenerational * weights.get("intergenerational", 0.33)
            )
        else:
            # Complete LEAD + HSI scoring (7 pillars)
            if weights is None:
                # Equal weight across all 7 pillars
                weights = {
                    "human_first": 1/7,
                    "social_good": 1/7,
                    "intergenerational": 1/7,
                    "leadership": 1/7,
                    "ethics": 1/7,
                    "strategy": 1/7,
                    "design": 1/7
                }

            overall = (
                human_first * weights.get("human_first", 1/7) +
                social_good * weights.get("social_good", 1/7) +
                intergenerational * weights.get("intergenerational", 1/7) +
                (leadership or 0) * weights.get("leadership", 1/7) +
                (ethics or 0) * weights.get("ethics", 1/7) +
                (strategy or 0) * weights.get("strategy", 1/7) +
                (design or 0) * weights.get("design", 1/7)
            )

        return round(overall, 2)


class AssessmentStatus(str, Enum):
    """Assessment result status."""
    PASS = "pass"  # System meets all requirements
    CONDITIONAL_PASS = "conditional_pass"  # System passes with conditions
    FAIL = "fail"  # System does not meet requirements
    PENDING = "pending"  # Assessment in progress


class AssessmentResult(BaseModel):
    """
    Complete assessment result for an AI system.

    Attributes:
        system: The evaluated AI system
        scores: Complete HSI + LEAD scores
        status: Overall assessment status
        issues: List of identified issues
        recommendations: List of recommendations
        timestamp: Assessment completion time
        assessor: Person or system conducting assessment
        metadata: Additional assessment data including LEAD assessment details
    """
    system: AISystem = Field(..., description="Evaluated system")
    scores: HSIScore = Field(..., description="HSI + LEAD scores")
    status: AssessmentStatus = Field(..., description="Assessment status")
    issues: List[str] = Field(default_factory=list, description="Identified issues")
    recommendations: List[str] = Field(default_factory=list, description="Recommendations")
    timestamp: datetime = Field(default_factory=datetime.now, description="Assessment time")
    assessor: str = Field(default="HSI Framework", description="Assessor name")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")

    # LEAD Framework assessment results (stored in metadata for extensibility)
    # Access via: result.metadata['leadership_assessment'], etc.

    def passes(self) -> bool:
        """Check if assessment passes requirements."""
        return self.status in [AssessmentStatus.PASS, AssessmentStatus.CONDITIONAL_PASS]

    def requires_high_risk_review(self) -> bool:
        """Check if system requires executive review."""
        return self.system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]

    def get_summary(self) -> Dict[str, Any]:
        """Get assessment summary including LEAD scores if available."""
        summary = {
            "system_name": self.system.name,
            "risk_level": self.system.risk_level.value,
            "status": self.status.value,
            "overall_score": self.scores.overall,
            "human_first_score": self.scores.human_first,
            "social_good_score": self.scores.social_good,
            "intergenerational_score": self.scores.intergenerational,
            "issues_count": len(self.issues),
            "recommendations_count": len(self.recommendations),
            "timestamp": self.timestamp.isoformat()
        }

        # Add LEAD scores if present
        if self.scores.leadership is not None:
            summary["leadership_score"] = self.scores.leadership
        if self.scores.ethics is not None:
            summary["ethics_score"] = self.scores.ethics
        if self.scores.strategy is not None:
            summary["strategy_score"] = self.scores.strategy
        if self.scores.design is not None:
            summary["design_score"] = self.scores.design

        return summary

    def has_lead_assessment(self) -> bool:
        """Check if LEAD framework assessment was performed."""
        return any([
            self.scores.leadership is not None,
            self.scores.ethics is not None,
            self.scores.strategy is not None,
            self.scores.design is not None
        ])


class GovernanceRecord(BaseModel):
    """
    Record of governance decision or review.

    Attributes:
        system_name: Name of AI system
        decision_type: Type of governance decision
        decision: The decision made
        approvers: List of approvers
        timestamp: Decision timestamp
        rationale: Decision rationale
        metadata: Additional governance data
    """
    system_name: str = Field(..., description="AI system name")
    decision_type: str = Field(..., description="Decision type (deployment, update, incident)")
    decision: str = Field(..., description="The decision made")
    approvers: List[str] = Field(..., description="List of approvers")
    timestamp: datetime = Field(default_factory=datetime.now, description="Decision time")
    rationale: str = Field(..., description="Decision rationale")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional data")


class IncidentReport(BaseModel):
    """
    AI incident report.

    Attributes:
        system_name: Name of affected AI system
        incident_type: Type of incident
        severity: Incident severity
        description: Incident description
        impact: Description of impact
        timestamp: Incident timestamp
        reported_by: Reporter name
        resolution_status: Current resolution status
        metadata: Additional incident data
    """
    system_name: str = Field(..., description="Affected system name")
    incident_type: str = Field(
        ...,
        description="Incident type (bias, privacy, safety, financial, security)"
    )
    severity: RiskLevel = Field(..., description="Incident severity")
    description: str = Field(..., description="Incident description")
    impact: str = Field(..., description="Impact description")
    timestamp: datetime = Field(default_factory=datetime.now, description="Incident time")
    reported_by: str = Field(..., description="Reporter name")
    resolution_status: str = Field(
        default="open",
        description="Status: open, investigating, resolved, closed"
    )
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional data")
