"""
Comprehensive HSI + LEAD Assessment.

Integrates all seven pillar validators:
- HSI Lens: Human-First, Social Good, Intergenerational
- LEAD Framework: Leadership, Ethics, AI Strategy, Design with Inclusivity

Produces complete assessment with scoring, issues, and recommendations.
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
from hsi_lens.lead.leadership import LeadershipValidator
from hsi_lens.lead.ethics import EthicsValidator
from hsi_lens.lead.strategy import AIStrategyValidator
from hsi_lens.lead.design import DesignInclusivityValidator


class HSIAssessment:
    """
    Comprehensive HSI + LEAD Framework assessment.

    Evaluates AI systems across all seven pillars:
    - HSI Lens: Human-First, Social Good, Intergenerational
    - LEAD Framework: Leadership, Ethics, AI Strategy, Design with Inclusivity

    Produces complete assessment with scores, issues, and recommendations.
    """

    def __init__(
        self,
        system: AISystem,
        config: Optional[Dict[str, Any]] = None,
        enable_lead: bool = True
    ):
        """
        Initialize comprehensive assessment.

        Args:
            system: AI system to assess
            config: Optional configuration (controls, metrics, etc.)
            enable_lead: Enable LEAD Framework assessment (default: True)
        """
        self.system = system
        self.config = config or {}
        self.enable_lead = enable_lead

        # Initialize HSI validators
        self.human_first_validator = HumanFirstValidator()
        self.social_good_validator = SocialGoodValidator()
        self.intergenerational_validator = IntergenerationalValidator()

        # Initialize LEAD validators (optional)
        if self.enable_lead:
            self.leadership_validator = LeadershipValidator()
            self.ethics_validator = EthicsValidator()
            self.strategy_validator = AIStrategyValidator()
            self.design_validator = DesignInclusivityValidator()

    def evaluate(self) -> AssessmentResult:
        """
        Run complete HSI + LEAD evaluation.

        Returns:
            Complete assessment result with all 7 pillars (or 3 if LEAD disabled)
        """
        # Extract configuration for HSI pillars
        human_first_config = self.config.get("human_first", {})
        social_good_config = self.config.get("social_good", {})
        intergenerational_config = self.config.get("intergenerational", {})

        # Run HSI validators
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

        # Initialize LEAD assessments as None
        leadership_assessment = None
        ethics_assessment = None
        strategy_assessment = None
        design_assessment = None

        # Run LEAD validators if enabled
        if self.enable_lead:
            leadership_config = self.config.get("leadership", {})
            ethics_config = self.config.get("ethics", {})
            strategy_config = self.config.get("strategy", {})
            design_config = self.config.get("design", {})

            leadership_assessment = self.leadership_validator.validate(
                system=self.system,
                **leadership_config
            )

            ethics_assessment = self.ethics_validator.validate(
                system=self.system,
                **ethics_config
            )

            strategy_assessment = self.strategy_validator.validate(
                system=self.system,
                **strategy_config
            )

            design_assessment = self.design_validator.validate(
                system=self.system,
                **design_config
            )

        # Calculate overall score with all pillars
        score_params = {
            "human_first": hf_assessment.score,
            "social_good": sg_assessment.score,
            "intergenerational": ig_assessment.score,
        }

        if self.enable_lead and leadership_assessment:
            score_params["leadership"] = leadership_assessment.score
            score_params["ethics"] = ethics_assessment.score
            score_params["strategy"] = strategy_assessment.score
            score_params["design"] = design_assessment.score

        overall_score = HSIScore.calculate_overall(**score_params)

        # Create comprehensive score object
        hsi_score = HSIScore(
            human_first=hf_assessment.score,
            social_good=sg_assessment.score,
            intergenerational=ig_assessment.score,
            leadership=leadership_assessment.score if leadership_assessment else None,
            ethics=ethics_assessment.score if ethics_assessment else None,
            strategy=strategy_assessment.score if strategy_assessment else None,
            design=design_assessment.score if design_assessment else None,
            overall=overall_score
        )

        # Aggregate issues from all pillars
        all_issues = []
        all_issues.extend([f"[Human-First] {issue}" for issue in hf_assessment.issues])
        all_issues.extend([f"[Social Good] {issue}" for issue in sg_assessment.issues])
        all_issues.extend([f"[Intergenerational] {issue}" for issue in ig_assessment.issues])

        if self.enable_lead:
            all_issues.extend([f"[Leadership] {issue}" for issue in leadership_assessment.issues])
            all_issues.extend([f"[Ethics] {issue}" for issue in ethics_assessment.issues])
            all_issues.extend([f"[Strategy] {issue}" for issue in strategy_assessment.issues])
            all_issues.extend([f"[Design] {issue}" for issue in design_assessment.issues])

        # Generate recommendations
        recommendations = self._generate_recommendations(
            hf_assessment, sg_assessment, ig_assessment, hsi_score,
            leadership_assessment, ethics_assessment, strategy_assessment, design_assessment
        )

        # Determine status
        status = self._determine_status(hsi_score, all_issues, self.system.risk_level)

        # Build metadata with all assessment details
        metadata = {
            "human_first_details": hf_assessment.dict(),
            "social_good_details": sg_assessment.dict(),
            "intergenerational_details": ig_assessment.dict(),
        }

        if self.enable_lead:
            metadata.update({
                "leadership_details": leadership_assessment.dict(),
                "ethics_details": ethics_assessment.dict(),
                "strategy_details": strategy_assessment.dict(),
                "design_details": design_assessment.dict(),
                "framework": "HSI + LEAD (7 pillars)"
            })
        else:
            metadata["framework"] = "HSI Only (3 pillars)"

        # Create result
        assessor_version = "v0.5.0" if self.enable_lead else "v0.1.0"
        result = AssessmentResult(
            system=self.system,
            scores=hsi_score,
            status=status,
            issues=all_issues,
            recommendations=recommendations,
            timestamp=datetime.now(),
            assessor=f"HSI Framework {assessor_version}",
            metadata=metadata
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

        # Collect all pillar scores (both HSI and LEAD if available)
        pillar_scores = [
            score.human_first,
            score.social_good,
            score.intergenerational
        ]

        # Add LEAD scores if present
        if score.leadership is not None:
            pillar_scores.extend([
                score.leadership,
                score.ethics,
                score.strategy,
                score.design
            ])

        # Check overall score
        if score.overall >= threshold["pass"]:
            # Check individual pillars - all must be above 70
            if min(pillar_scores) >= 70:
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
        score: HSIScore,
        leadership_assessment: Any = None,
        ethics_assessment: Any = None,
        strategy_assessment: Any = None,
        design_assessment: Any = None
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

        # LEAD Framework recommendations (if enabled)
        if leadership_assessment and leadership_assessment.score < 75:
            if not leadership_assessment.has_clear_ownership:
                recommendations.append("[Leadership] Define clear accountability mappings with named roles")
            if not leadership_assessment.has_escalation_path:
                recommendations.append("[Leadership] Establish escalation paths for all decision areas")
            if not leadership_assessment.has_kill_switch_authority and self.system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
                recommendations.append("[Leadership] Define kill switch authority for high-risk system")

        if ethics_assessment and ethics_assessment.score < 75:
            if len(ethics_assessment.harm_prevention_controls) < 2:
                recommendations.append("[Ethics] Implement comprehensive harm prevention controls (bias audit, red team, safety bounds)")
            if len(ethics_assessment.ethical_boundaries_enforced) < 2:
                recommendations.append("[Ethics] Enforce ethical boundaries (no manipulation, no deception, no discrimination)")
            if not ethics_assessment.has_consent_framework and self.system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
                recommendations.append("[Ethics] Implement user consent framework for high-risk system")

        if strategy_assessment and strategy_assessment.score < 75:
            if not strategy_assessment.has_sustainable_economics:
                recommendations.append("[Strategy] Validate economic sustainability with predictable cost models")
            if not strategy_assessment.has_technical_capability:
                recommendations.append("[Strategy] Verify team technical capability before scaling")
            if not strategy_assessment.has_scaling_plan and self.system.deployment_stage == "production":
                recommendations.append("[Strategy] Define formal scaling plan for production system")

        if design_assessment and design_assessment.score < 75:
            if len(design_assessment.universal_design_principles) < 3:
                recommendations.append("[Design] Implement universal design principles (equitable use, flexibility, simple interface)")
            if len(design_assessment.language_support) < 2:
                recommendations.append("[Design] Add multilingual support for broader accessibility")
            if not design_assessment.has_benefit_analysis and self.system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
                recommendations.append("[Design] Conduct benefit distribution analysis for high-risk system")

        # Risk-specific recommendations
        if self.system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
            if score.overall < 85:
                recommendations.append("High-risk system requires executive review before deployment")

        # General recommendations
        if len(recommendations) == 0 and score.overall < 90:
            recommendations.append("Continue monitoring and iterative improvement")

        return recommendations
