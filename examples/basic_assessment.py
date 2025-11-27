"""
Basic HSI Assessment Example.

Demonstrates how to conduct a basic HSI assessment on an AI system.
"""

from hsi_lens import HSIFramework, AISystem, RiskLevel, SystemCategory
from hsi_lens.assessments import HSIAssessment
from hsi_lens.validators import HumanFirstValidator
from hsi_lens.validators.human_first import PrivacyControl, FairnessMetric, PsychologicalSafety

# Create an AI system
system = AISystem(
    name="Questy AI Assistant",
    description="AI chatbot for user support and education on Web3 platform",
    category=SystemCategory.USER_ENGAGEMENT,
    risk_level=RiskLevel.HIGH,
    stakeholders=["users", "support_team", "product_team"],
    deployment_stage="beta"
)

# Configure assessment with controls and metrics
assessment_config = {
    "human_first": {
        "privacy_controls": [
            PrivacyControl(
                control="data_minimization",
                implemented=True,
                standard="GDPR"
            ),
            PrivacyControl(
                control="consent_management",
                implemented=True,
                standard="GDPR"
            ),
            PrivacyControl(
                control="right_to_deletion",
                implemented=True,
                standard="GDPR"
            ),
        ],
        "fairness_metrics": [
            FairnessMetric(
                metric_name="demographic_parity",
                value=0.92,
                threshold=0.80,
                passes=True
            ),
        ],
        "psychological_safety": [
            PsychologicalSafety(
                control="no_emotional_bonding",
                implemented=True,
                category="dependency"
            ),
            PsychologicalSafety(
                control="crisis_escalation",
                implemented=True,
                category="crisis"
            ),
        ],
        "human_in_loop": True,
        "explainability": True,
    },
    "social_good": {
        "equity_analysis": True,
        "stakeholder_engagement": True,
    },
    "intergenerational": {
        "century_thinking": False,
        "reversibility": True,
    }
}

# Run assessment
assessment = HSIAssessment(system, assessment_config)
result = assessment.evaluate()

# Display results
print(f"\n{'='*60}")
print(f"HSI Assessment Results for: {result.system.name}")
print(f"{'='*60}\n")

print(f"Overall Score: {result.scores.overall}/100")
print(f"  Human-First: {result.scores.human_first}/100")
print(f"  Social Good: {result.scores.social_good}/100")
print(f"  Intergenerational: {result.scores.intergenerational}/100")
print(f"\nStatus: {result.status.value.upper()}")

if result.issues:
    print(f"\nIssues Found ({len(result.issues)}):")
    for issue in result.issues:
        print(f"  • {issue}")

if result.recommendations:
    print(f"\nRecommendations ({len(result.recommendations)}):")
    for rec in result.recommendations:
        print(f"  • {rec}")

print(f"\n{'='*60}\n")

# Register with framework for tracking
framework = HSIFramework()
framework.register_system(system)
framework.record_assessment(result)

# Check if system requires review
if result.requires_high_risk_review():
    print("⚠️  This high-risk system requires executive governance review.\n")
