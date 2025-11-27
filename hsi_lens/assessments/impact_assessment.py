"""
Pre-Deployment Impact Assessment.

Comprehensive impact assessment required before AI system deployment,
covering privacy, security, bias, and societal impact.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel


class PrivacyImpactAssessment(BaseModel):
    """Privacy Impact Assessment (PIA) result."""
    data_collected: List[str] = Field(..., description="Types of data collected")
    data_purpose: str = Field(..., description="Purpose of data collection")
    data_retention: str = Field(..., description="Data retention period")
    data_sharing: List[str] = Field(default_factory=list, description="Third parties with data access")
    user_rights: List[str] = Field(..., description="User rights (access, deletion, etc.)")
    compliance: List[str] = Field(..., description="Compliance standards (GDPR, CCPA, etc.)")
    risks: List[str] = Field(default_factory=list, description="Identified privacy risks")
    mitigations: List[str] = Field(default_factory=list, description="Risk mitigations")
    approved: bool = Field(default=False, description="PIA approval status")


class SecurityImpactAssessment(BaseModel):
    """Security Impact Assessment result."""
    attack_vectors: List[str] = Field(..., description="Identified attack vectors")
    controls: List[str] = Field(..., description="Security controls in place")
    vulnerabilities: List[str] = Field(default_factory=list, description="Known vulnerabilities")
    threat_model: str = Field(..., description="Threat model documentation")
    incident_response: bool = Field(..., description="Incident response plan exists")
    penetration_tested: bool = Field(default=False, description="Penetration testing completed")
    approved: bool = Field(default=False, description="Security approval status")


class BiasImpactAssessment(BaseModel):
    """Bias and Fairness Impact Assessment result."""
    demographic_groups: List[str] = Field(..., description="Demographic groups considered")
    fairness_metrics: Dict[str, float] = Field(..., description="Measured fairness metrics")
    bias_testing: List[str] = Field(..., description="Bias tests conducted")
    disparate_impact: List[str] = Field(default_factory=list, description="Identified disparate impacts")
    mitigations: List[str] = Field(default_factory=list, description="Bias mitigations")
    approved: bool = Field(default=False, description="Bias assessment approval status")


class SocietalImpactAssessment(BaseModel):
    """Societal Impact Assessment result."""
    affected_communities: List[str] = Field(..., description="Affected communities")
    positive_impacts: List[str] = Field(..., description="Positive societal impacts")
    negative_impacts: List[str] = Field(..., description="Negative societal impacts")
    stakeholder_engagement: bool = Field(..., description="Stakeholder engagement conducted")
    ethical_review: bool = Field(..., description="Ethical review completed")
    public_disclosure: bool = Field(default=False, description="Public disclosure planned")
    approved: bool = Field(default=False, description="Societal impact approval status")


class ImpactAssessment:
    """
    Comprehensive Pre-Deployment Impact Assessment.

    Conducts privacy, security, bias, and societal impact assessments
    required before deploying AI systems.
    """

    def __init__(self, system: AISystem):
        """
        Initialize Impact Assessment.

        Args:
            system: AI system to assess
        """
        self.system = system
        self.privacy_assessment: Optional[PrivacyImpactAssessment] = None
        self.security_assessment: Optional[SecurityImpactAssessment] = None
        self.bias_assessment: Optional[BiasImpactAssessment] = None
        self.societal_assessment: Optional[SocietalImpactAssessment] = None

    def assess_privacy(
        self,
        data_collected: List[str],
        data_purpose: str,
        data_retention: str,
        user_rights: List[str],
        compliance: List[str],
        **kwargs: Any
    ) -> PrivacyImpactAssessment:
        """
        Conduct Privacy Impact Assessment.

        Args:
            data_collected: Types of data collected
            data_purpose: Purpose of collection
            data_retention: Retention period
            user_rights: User rights provided
            compliance: Compliance standards
            **kwargs: Additional fields

        Returns:
            Privacy Impact Assessment result
        """
        self.privacy_assessment = PrivacyImpactAssessment(
            data_collected=data_collected,
            data_purpose=data_purpose,
            data_retention=data_retention,
            user_rights=user_rights,
            compliance=compliance,
            **kwargs
        )
        return self.privacy_assessment

    def assess_security(
        self,
        attack_vectors: List[str],
        controls: List[str],
        threat_model: str,
        incident_response: bool,
        **kwargs: Any
    ) -> SecurityImpactAssessment:
        """
        Conduct Security Impact Assessment.

        Args:
            attack_vectors: Identified attack vectors
            controls: Security controls
            threat_model: Threat model documentation
            incident_response: Whether incident response exists
            **kwargs: Additional fields

        Returns:
            Security Impact Assessment result
        """
        self.security_assessment = SecurityImpactAssessment(
            attack_vectors=attack_vectors,
            controls=controls,
            threat_model=threat_model,
            incident_response=incident_response,
            **kwargs
        )
        return self.security_assessment

    def assess_bias(
        self,
        demographic_groups: List[str],
        fairness_metrics: Dict[str, float],
        bias_testing: List[str],
        **kwargs: Any
    ) -> BiasImpactAssessment:
        """
        Conduct Bias and Fairness Impact Assessment.

        Args:
            demographic_groups: Demographics considered
            fairness_metrics: Measured fairness metrics
            bias_testing: Bias tests conducted
            **kwargs: Additional fields

        Returns:
            Bias Impact Assessment result
        """
        self.bias_assessment = BiasImpactAssessment(
            demographic_groups=demographic_groups,
            fairness_metrics=fairness_metrics,
            bias_testing=bias_testing,
            **kwargs
        )
        return self.bias_assessment

    def assess_societal_impact(
        self,
        affected_communities: List[str],
        positive_impacts: List[str],
        negative_impacts: List[str],
        stakeholder_engagement: bool,
        ethical_review: bool,
        **kwargs: Any
    ) -> SocietalImpactAssessment:
        """
        Conduct Societal Impact Assessment.

        Args:
            affected_communities: Affected communities
            positive_impacts: Positive impacts
            negative_impacts: Negative impacts
            stakeholder_engagement: Whether engagement occurred
            ethical_review: Whether ethical review completed
            **kwargs: Additional fields

        Returns:
            Societal Impact Assessment result
        """
        self.societal_assessment = SocietalImpactAssessment(
            affected_communities=affected_communities,
            positive_impacts=positive_impacts,
            negative_impacts=negative_impacts,
            stakeholder_engagement=stakeholder_engagement,
            ethical_review=ethical_review,
            **kwargs
        )
        return self.societal_assessment

    def is_complete(self) -> bool:
        """Check if all required assessments are complete."""
        required_for_risk = {
            RiskLevel.CRITICAL: ["privacy", "security", "bias", "societal"],
            RiskLevel.HIGH: ["privacy", "security", "bias", "societal"],
            RiskLevel.MEDIUM: ["privacy", "security", "bias"],
            RiskLevel.LOW: ["privacy", "security"],
        }

        required = required_for_risk.get(self.system.risk_level, [])

        return all([
            "privacy" not in required or self.privacy_assessment is not None,
            "security" not in required or self.security_assessment is not None,
            "bias" not in required or self.bias_assessment is not None,
            "societal" not in required or self.societal_assessment is not None,
        ])

    def is_approved(self) -> bool:
        """Check if all completed assessments are approved."""
        assessments = [
            a for a in [
                self.privacy_assessment,
                self.security_assessment,
                self.bias_assessment,
                self.societal_assessment
            ] if a is not None
        ]

        return all(a.approved for a in assessments)

    def get_summary(self) -> Dict[str, Any]:
        """Get assessment summary."""
        return {
            "system_name": self.system.name,
            "risk_level": self.system.risk_level.value,
            "complete": self.is_complete(),
            "approved": self.is_approved(),
            "assessments": {
                "privacy": self.privacy_assessment is not None,
                "security": self.security_assessment is not None,
                "bias": self.bias_assessment is not None,
                "societal": self.societal_assessment is not None,
            },
            "timestamp": datetime.now().isoformat()
        }
