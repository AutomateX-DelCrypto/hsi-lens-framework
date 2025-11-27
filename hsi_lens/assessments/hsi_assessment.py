"""
Comprehensive HSI Assessment.

Integrates all three HSI pillar validators (Human-First, Social Good,
Intergenerational) to produce a complete assessment with scoring and
recommendations.
"""

from typing import Dict, Any, Optional
from datetime import datetime

from hsi_lens.core.models import (
    AISystem,
    AssessmentResult,
    AssessmentStatus,
    HSIScore,
    RiskLevel,
)
from hsi_lens.validators import (
    HumanFirstValidator,
    SocialGoodValidator,
    IntergenerationalValidator,
)


class HSIAssessment:
    """
    Comprehensive HSI Lens assessment.

    Evaluates AI systems across all three HSI pillars and produces
    a complete assessment with scores, issues, and recommendations.
    """

    def __init__(
        self,
        system: AISystem,
        config: Optional[Dict[str, Any]] = None
    ):
        """
        Initialize HSI Assessment.

        Args:
            system: AI system to assess
            config: Optional configuration (controls, metrics, etc.)
        """
        self.system = system
        self.config = config or {}

        # Initialize validators
        self.human_first_validator = HumanFirstValidator()
        self.social_good_validator = SocialGoodValidator()
        self.intergenerational_validator = IntergenerationalValidator()

    def evaluate(self) -> AssessmentResult:
        """
        Run complete HSI evaluation.

        Returns:
            Complete assessment result
        """
        # Extract configuration
        human_first_config = self.config.get("human_first", {})
        social_good_config = self.config.get("social_good", {})
        intergenerational_config = self.config.get("intergenerational", {})

        # Run validators
        hf_assessment = self.human_first_validator.validate(
            system=self.system,
            **human_first_config
        )

        sg_assessment = self.social_good_validator.validate(
            system=self.system,
            **social_good_config
        )

        ig_assessment = self.intergenerational_validator.validate(
            system=self.system,
            **intergenerational_config
        )

        # Calculate overall HSI score
        hsi_score = HSIScore(
            human_first=hf_assessment.score,
            social_good=sg_assessment.score,
            intergenerational=ig_assessment.score,
            overall=HSIScore.calculate_overall(
                hf_assessment.score,
                sg_assessment.score,
                ig_assessment.score
            )
        )

        # Aggregate issues
        all_issues = []
        all_issues.extend([f"[Human-First] {issue}" for issue in hf_assessment.issues])
        all_issues.extend([f"[Social Good] {issue}" for issue in sg_assessment.issues])
        all_issues.extend([f"[Intergenerational] {issue}" for issue in ig_assessment.issues])

        # Generate recommendations
        recommendations = self._generate_recommendations(
            hf_assessment, sg_assessment, ig_assessment, hsi_score
        )

        # Determine status
        status = self._determine_status(hsi_score, all_issues, self.system.risk_level)

        # Create result
        result = AssessmentResult(
            system=self.system,
            scores=hsi_score,
            status=status,
            issues=all_issues,
            recommendations=recommendations,
            timestamp=datetime.now(),
            assessor="HSI Framework v0.1.0",
            metadata={
                "human_first_details": hf_assessment.dict(),
                "social_good_details": sg_assessment.dict(),
                "intergenerational_details": ig_assessment.dict(),
            }
        )

        return result

    def _determine_status(
        self,
        score: HSIScore,
        issues: list,
        risk_level: RiskLevel
    ) -> AssessmentStatus:
        """Determine assessment status based on scores and risk level."""
        # Define thresholds by risk level
        thresholds = {
            RiskLevel.CRITICAL: {"pass": 90, "conditional": 80},
            RiskLevel.HIGH: {"pass": 85, "conditional": 75},
            RiskLevel.MEDIUM: {"pass": 75, "conditional": 65},
            RiskLevel.LOW: {"pass": 70, "conditional": 60},
        }

        threshold = thresholds.get(risk_level, thresholds[RiskLevel.MEDIUM])

        # Check overall score
        if score.overall >= threshold["pass"]:
            # Check individual pillars
            if min(score.human_first, score.social_good, score.intergenerational) >= 70:
                return AssessmentStatus.PASS
            else:
                return AssessmentStatus.CONDITIONAL_PASS

        elif score.overall >= threshold["conditional"]:
            return AssessmentStatus.CONDITIONAL_PASS

        else:
            return AssessmentStatus.FAIL

    def _generate_recommendations(
        self,
        hf_assessment: Any,
        sg_assessment: Any,
        ig_assessment: Any,
        score: HSIScore
    ) -> list:
        """Generate recommendations based on assessment results."""
        recommendations = []

        # Human-First recommendations
        if hf_assessment.score < 75:
            if not hf_assessment.privacy_controls:
                recommendations.append("Implement comprehensive privacy and consent controls")
            if not hf_assessment.fairness_metrics:
                recommendations.append("Define and measure fairness metrics across demographics")
            if not hf_assessment.psychological_safety:
                recommendations.append("Add psychological safety controls to prevent dependency and harm")
            if not hf_assessment.human_in_loop:
                recommendations.append("Implement human-in-the-loop for critical decisions")

        # Social Good recommendations
        if sg_assessment.score < 75:
            if not sg_assessment.community_impacts:
                recommendations.append("Conduct community impact assessment")
            if not sg_assessment.equity_analysis:
                recommendations.append("Perform equity analysis across user populations")
            if len(sg_assessment.vulnerable_protections) < 3:
                recommendations.append("Expand protections for vulnerable user groups")

        # Intergenerational recommendations
        if ig_assessment.score < 75:
            if not ig_assessment.long_term_consequences:
                recommendations.append("Model long-term consequences across 5, 10, 25, 50, and 100 year horizons")
            if not ig_assessment.sustainability_metrics:
                recommendations.append("Measure and optimize environmental and compute sustainability")
            if not ig_assessment.systemic_risks:
                recommendations.append("Assess systemic risks including cascading failures")

        # Risk-specific recommendations
        if self.system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if score.overall < 85:
                recommendations.append("High-risk system requires executive review before deployment")

        # General recommendations
        if len(recommendations) == 0 and score.overall < 90:
            recommendations.append("Continue monitoring and iterative improvement")

        return recommendations
