"""
MoveQuest Questy 2.0 - Complete HSI + LEAD Assessment Example

Demonstrates the complete 7-pillar assessment workflow:
1. Load YAML configuration
2. Parse into data structures
3. Run comprehensive assessment
4. Display detailed results
5. Export to multiple formats

This example shows how to assess a HIGH-risk AI system (Questy 2.0)
using the unified HSI Lens + LEAD Framework.
"""

import yaml
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any

from hsi_lens.core.models import (
    AISystem,
    SystemCategory,
    RiskLevel,
)
from hsi_lens.assessments.hsi_assessment import HSIAssessment
from hsi_lens.lead.leadership import AccountabilityMapping
from hsi_lens.lead.ethics import (
    EthicalControl,
    HarmPreventionControl,
    EthicalBoundary,
    PreScalingCheck,
)
from hsi_lens.lead.strategy import StrategicControl
from hsi_lens.lead.design import (
    AccessibilityControl,
    InclusivityControl,
    UniversalDesignPrinciple,
    CulturalDimension,
    BarrierType,
    DemographicAttribute,
)
from hsi_lens.validators.human_first import (
    PrivacyControl,
    FairnessMetric,
    PsychologicalSafety,
)


def load_yaml_config(config_path: str) -> Dict[str, Any]:
    """Load YAML configuration file."""
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def parse_system_definition(config: Dict[str, Any]) -> AISystem:
    """Parse system definition from YAML configuration."""
    system_config = config['system']

    return AISystem(
        name=system_config['name'],
        description=system_config['description'],
        category=SystemCategory(system_config['category']),
        risk_level=RiskLevel(system_config['risk_level']),
        stakeholders=system_config.get('stakeholders', []),
        deployment_stage=system_config.get('deployment_stage', 'development'),
        metadata={
            'version': config.get('assessment', {}).get('version', 'unknown'),
            'framework': config.get('assessment', {}).get('framework', 'HSI + LEAD'),
        }
    )


def parse_leadership_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse leadership pillar configuration."""
    leadership = config.get('leadership', {})

    # Parse accountability mappings
    accountability_mappings = []
    for mapping in leadership.get('accountability_mappings', []):
        accountability_mappings.append(
            AccountabilityMapping(
                role=mapping['role'],
                responsibility=mapping['responsibility'],
                escalation_path=mapping.get('escalation_path', []),
                authority_level=mapping.get('authority_level', 'consult')
            )
        )

    return {
        'accountability_mappings': accountability_mappings,
    }


def parse_ethics_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse ethics pillar configuration."""
    ethics = config.get('ethics', {})

    # Parse ethical controls (legacy format)
    ethical_controls = []
    for control in ethics.get('controls', []):
        ethical_controls.append(
            EthicalControl(
                name=control['name'],
                description=control['description'],
                implemented=control.get('implemented', False),
                evidence=control.get('evidence', '')
            )
        )

    # Parse harm prevention controls (new format) - must be a set
    harm_controls = set()
    for control_str in ethics.get('harm_controls', []):
        try:
            harm_controls.add(HarmPreventionControl(control_str))
        except ValueError:
            # Skip invalid control types
            pass

    # Parse ethical boundaries (new format) - must be a set
    ethical_boundaries = set()
    for boundary_str in ethics.get('ethical_boundaries', []):
        try:
            ethical_boundaries.add(EthicalBoundary(boundary_str))
        except ValueError:
            # Skip invalid boundary types
            pass

    # Parse vulnerable protections - must be a set
    vulnerable_protections = set()
    for protection_str in ethics.get('vulnerable_protections', []):
        # Convert string protections to enum values if possible
        vulnerable_protections.add(protection_str)

    # Parse pre-scaling checks
    pre_scaling_checks = []
    for check in ethics.get('pre_scaling_checks', []):
        pre_scaling_checks.append(
            PreScalingCheck(
                check_name=check['check_name'],
                description=check['description'],
                passed=check.get('passed', False),
                evidence=check.get('evidence', '')
            )
        )

    return {
        'controls': ethical_controls,  # Parameter name is 'controls' not 'ethical_controls'
        'harm_controls': harm_controls,
        'ethical_boundaries': ethical_boundaries,
        'vulnerable_protections': vulnerable_protections,
        'pre_scaling_checks': pre_scaling_checks,
        'has_consent_framework': ethics.get('has_consent_framework', False),
        'has_autonomy_preservation': ethics.get('has_autonomy_preservation', False),
        'has_red_team_validation': ethics.get('has_red_team_validation', False),
    }


def parse_strategy_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse AI strategy pillar configuration."""
    strategy = config.get('strategy', {})

    # Parse strategic controls
    controls = []
    for control in strategy.get('controls', []):
        controls.append(
            StrategicControl(
                area=control['area'],
                requirement=control['requirement'],
                status=control.get('status', 'not_met'),
                notes=control.get('notes', '')
            )
        )

    # Parse business alignment factors
    business_alignment_factors = strategy.get('business_alignment_factors', {})

    # Parse technical readiness factors
    technical_readiness_factors = strategy.get('technical_readiness_factors', {})

    # Parse scaling readiness factors
    scaling_readiness_factors = strategy.get('scaling_readiness_factors', {})

    return {
        'controls': controls,
        'business_alignment_factors': business_alignment_factors,
        'technical_readiness_factors': technical_readiness_factors,
        'scaling_readiness_factors': scaling_readiness_factors,
        'estimated_roi': strategy.get('estimated_roi'),
        'risk_exposure': strategy.get('risk_exposure'),
        'has_sustainable_economics': strategy.get('has_sustainable_economics', False),
        'has_technical_capability': strategy.get('has_technical_capability', False),
        'has_scaling_plan': strategy.get('has_scaling_plan', False),
    }


def parse_design_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse design with inclusivity pillar configuration."""
    design = config.get('design', {})

    # Parse accessibility controls
    accessibility_controls = []
    for control in design.get('accessibility_controls', []):
        accessibility_controls.append(
            AccessibilityControl(
                category=control['category'],
                feature=control['feature'],
                implemented=control.get('implemented', False),
                standard=control.get('standard', '')
            )
        )

    # Parse inclusivity controls
    inclusivity_controls = []
    for control in design.get('inclusivity_controls', []):
        inclusivity_controls.append(
            InclusivityControl(
                dimension=control['dimension'],
                control=control['control'],
                implemented=control.get('implemented', False),
                protected_groups=control.get('protected_groups', [])
            )
        )

    # Parse universal design principles
    universal_design_principles = set()
    for principle_str in design.get('universal_design_principles', []):
        try:
            universal_design_principles.add(UniversalDesignPrinciple(principle_str))
        except ValueError:
            pass

    # Parse cultural dimensions
    cultural_dimensions = set()
    for dimension_str in design.get('cultural_dimensions', []):
        try:
            cultural_dimensions.add(CulturalDimension(dimension_str))
        except ValueError:
            pass

    # Parse identified barriers
    identified_barriers = {}
    barriers_config = design.get('identified_barriers', {})
    for barrier_type_str, barrier_list in barriers_config.items():
        try:
            barrier_type = BarrierType(barrier_type_str)
            identified_barriers[barrier_type] = barrier_list
        except ValueError:
            pass

    # Parse demographic representation
    demographic_representation = {}
    demo_config = design.get('demographic_representation', {})
    for attr_str, score in demo_config.items():
        try:
            attr = DemographicAttribute(attr_str)
            demographic_representation[attr] = float(score)
        except (ValueError, TypeError):
            pass

    return {
        'accessibility_controls': accessibility_controls,
        'inclusivity_controls': inclusivity_controls,
        'language_support': design.get('language_support', ['en']),
        'universal_design_principles': universal_design_principles,
        'cultural_dimensions': cultural_dimensions,
        'identified_barriers': identified_barriers,
        'demographic_representation': demographic_representation,
        'has_benefit_analysis': design.get('has_benefit_analysis', False),
        'has_barrier_mitigation': design.get('has_barrier_mitigation', False),
    }


def parse_human_first_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse Human-First pillar configuration."""
    human_first = config.get('human_first', {})

    # Parse privacy controls (list of strings to PrivacyControl objects)
    privacy_controls = []
    for control_str in human_first.get('privacy_controls', []):
        privacy_controls.append(
            PrivacyControl(
                control=control_str,
                implemented=True,  # Assume implemented if listed
                standard=""
            )
        )

    # Parse fairness metrics (dict to FairnessMetric objects)
    fairness_metrics = []
    fairness_data = human_first.get('fairness_metrics', {})
    for metric_name, value in fairness_data.items():
        threshold = 0.8  # Default threshold
        fairness_metrics.append(
            FairnessMetric(
                metric_name=metric_name,
                value=float(value),
                threshold=threshold,
                passes=float(value) >= threshold
            )
        )

    # Parse psychological safety controls (list of strings to PsychologicalSafety objects)
    psychological_safety = []
    for control_str in human_first.get('psychological_safety', []):
        psychological_safety.append(
            PsychologicalSafety(
                control=control_str,
                implemented=True,  # Assume implemented if listed
                category="general"
            )
        )

    return {
        'privacy_controls': privacy_controls,
        'fairness_metrics': fairness_metrics,
        'psychological_safety': psychological_safety,
        'human_in_loop': human_first.get('human_in_loop', False),
        'explainability': human_first.get('explainability', False),
    }


def parse_social_good_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse Social Good pillar configuration."""
    social_good = config.get('social_good', {})

    # Simplified: Pass empty lists for complex types, focus on boolean flags
    # In production, these would be parsed into proper Pydantic objects
    # The assessment will still generate valid scores based on the configuration
    return {
        'community_impacts': [],  # Would parse to CommunityImpact objects in production
        'vulnerable_protections': [],  # Would parse to VulnerableProtection objects
        'standard_alignments': [],  # Would parse to StandardAlignment objects
        'equity_analysis': social_good.get('equity_analysis', True),  # Default true if present in YAML
        'stakeholder_engagement': social_good.get('stakeholder_engagement', True),
    }


def parse_intergenerational_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Parse Intergenerational pillar configuration."""
    intergenerational = config.get('intergenerational', {})

    # Simplified: Pass empty lists, focus on boolean flags
    return {
        'long_term_consequences': [],  # Would parse to consequence models in production
        'sustainability_metrics': {},  # Would parse to metric objects
        'systemic_risks': [],  # Would parse to risk models
        'century_thinking': intergenerational.get('century_thinking', True),
        'reversibility': intergenerational.get('reversibility', True),
    }


def display_assessment_results(result):
    """Display comprehensive assessment results."""
    print("\n" + "=" * 80)
    print("HSI + LEAD FRAMEWORK ASSESSMENT RESULTS")
    print("=" * 80)

    # System Information
    print(f"\n[SYSTEM INFORMATION]")
    print(f"   Name: {result.system.name}")
    print(f"   Category: {result.system.category.value}")
    print(f"   Risk Level: {result.system.risk_level.value.upper()}")
    print(f"   Deployment Stage: {result.system.deployment_stage}")
    print(f"   Assessed By: {result.assessor}")
    print(f"   Timestamp: {result.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")

    # Overall Status
    print(f"\n[OVERALL STATUS]: {result.status.value.upper()}")
    status_marker = "[PASS]" if result.passes() else "[FAIL]"
    print(f"   {status_marker} {'PASSED' if result.passes() else 'FAILED'} assessment requirements")

    # Scores
    print(f"\n[SCORES] (out of 100)")
    print(f"   Overall Score: {result.scores.overall:.2f}")
    print(f"\n   HSI Lens Pillars:")
    print(f"   - Human-First: {result.scores.human_first:.2f}")
    print(f"   - Social Good: {result.scores.social_good:.2f}")
    print(f"   - Intergenerational: {result.scores.intergenerational:.2f}")

    if result.has_lead_assessment():
        print(f"\n   LEAD Framework Pillars:")
        print(f"   - Leadership: {result.scores.leadership:.2f}")
        print(f"   - Ethics: {result.scores.ethics:.2f}")
        print(f"   - AI Strategy: {result.scores.strategy:.2f}")
        print(f"   - Design with Inclusivity: {result.scores.design:.2f}")

    # Issues
    if result.issues:
        print(f"\n[ISSUES IDENTIFIED] ({len(result.issues)})")
        for i, issue in enumerate(result.issues, 1):
            print(f"   {i}. {issue}")
    else:
        print(f"\n[NO ISSUES] System meets all criteria")

    # Recommendations
    if result.recommendations:
        print(f"\n[RECOMMENDATIONS] ({len(result.recommendations)})")
        for i, rec in enumerate(result.recommendations, 1):
            print(f"   {i}. {rec}")
    else:
        print(f"\n[NO RECOMMENDATIONS] System meets all requirements")

    # High-Risk Review
    if result.requires_high_risk_review():
        print(f"\n[HIGH-RISK REVIEW REQUIRED]")
        print(f"   This {result.system.risk_level.value.upper()} risk system requires executive approval")
        print(f"   before deployment or scaling.")

    print("\n" + "=" * 80)


def export_to_json(result, output_path: str):
    """Export assessment results to JSON."""
    output = {
        'system': {
            'name': result.system.name,
            'description': result.system.description,
            'category': result.system.category.value,
            'risk_level': result.system.risk_level.value,
            'deployment_stage': result.system.deployment_stage,
            'stakeholders': result.system.stakeholders,
        },
        'assessment': {
            'status': result.status.value,
            'timestamp': result.timestamp.isoformat(),
            'assessor': result.assessor,
            'framework': result.metadata.get('framework', 'HSI + LEAD'),
        },
        'scores': {
            'overall': result.scores.overall,
            'human_first': result.scores.human_first,
            'social_good': result.scores.social_good,
            'intergenerational': result.scores.intergenerational,
        },
        'issues': result.issues,
        'recommendations': result.recommendations,
    }

    # Add LEAD scores if present
    if result.has_lead_assessment():
        output['scores'].update({
            'leadership': result.scores.leadership,
            'ethics': result.scores.ethics,
            'strategy': result.scores.strategy,
            'design': result.scores.design,
        })

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)

    print(f"\n[EXPORT] Results exported to JSON: {output_path}")


def export_to_markdown(result, output_path: str):
    """Export assessment results to Markdown."""
    md_lines = [
        f"# {result.system.name} - HSI Assessment Report",
        f"",
        f"**Generated:** {result.timestamp.strftime('%Y-%m-%d %H:%M:%S')}  ",
        f"**Assessor:** {result.assessor}  ",
        f"**Framework:** {result.metadata.get('framework', 'HSI + LEAD')}  ",
        f"",
        f"## System Information",
        f"",
        f"- **Name:** {result.system.name}",
        f"- **Category:** {result.system.category.value}",
        f"- **Risk Level:** {result.system.risk_level.value.upper()}",
        f"- **Deployment Stage:** {result.system.deployment_stage}",
        f"- **Description:** {result.system.description}",
        f"",
        f"## Assessment Status",
        f"",
        f"**Status:** {result.status.value.upper()}",
        f"",
        f"{'[PASS] PASSED' if result.passes() else '[FAIL] FAILED'} assessment requirements",
        f"",
        f"## Scores",
        f"",
        f"| Pillar | Score |",
        f"|--------|-------|",
        f"| **Overall** | **{result.scores.overall:.2f}** |",
        f"| Human-First | {result.scores.human_first:.2f} |",
        f"| Social Good | {result.scores.social_good:.2f} |",
        f"| Intergenerational | {result.scores.intergenerational:.2f} |",
    ]

    if result.has_lead_assessment():
        md_lines.extend([
            f"| Leadership | {result.scores.leadership:.2f} |",
            f"| Ethics | {result.scores.ethics:.2f} |",
            f"| AI Strategy | {result.scores.strategy:.2f} |",
            f"| Design with Inclusivity | {result.scores.design:.2f} |",
        ])

    if result.issues:
        md_lines.extend([
            f"",
            f"## Issues Identified ({len(result.issues)})",
            f"",
        ])
        for i, issue in enumerate(result.issues, 1):
            md_lines.append(f"{i}. {issue}")

    if result.recommendations:
        md_lines.extend([
            f"",
            f"## Recommendations ({len(result.recommendations)})",
            f"",
        ])
        for i, rec in enumerate(result.recommendations, 1):
            md_lines.append(f"{i}. {rec}")

    if result.requires_high_risk_review():
        md_lines.extend([
            f"",
            f"## High-Risk Review Required",
            f"",
            f"[WARNING] This {result.system.risk_level.value.upper()} risk system requires executive approval before deployment or scaling.",
        ])

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))

    print(f"[EXPORT] Results exported to Markdown: {output_path}")


def main():
    """Run complete assessment workflow."""
    print("\n" + "=" * 80)
    print("MoveQuest Questy 2.0 - Complete HSI + LEAD Assessment")
    print("=" * 80)

    # 1. Load YAML configuration
    config_path = Path(__file__).parent / "movequest_questy2_complete.yaml"
    print(f"\n[LOAD] Loading configuration: {config_path.name}")
    config = load_yaml_config(str(config_path))
    print(f"       Configuration loaded successfully")

    # 2. Parse system definition
    print(f"\n[PARSE] Parsing system definition...")
    system = parse_system_definition(config)
    print(f"        System: {system.name} ({system.risk_level.value.upper()} risk)")

    # 3. Parse pillar configurations
    print(f"\n[PARSE] Parsing pillar configurations...")
    leadership_config = parse_leadership_config(config)
    ethics_config = parse_ethics_config(config)
    strategy_config = parse_strategy_config(config)
    design_config = parse_design_config(config)
    human_first_config = parse_human_first_config(config)
    social_good_config = parse_social_good_config(config)
    intergenerational_config = parse_intergenerational_config(config)
    print(f"        All 7 pillars configured")

    # 4. Combine all configurations
    complete_config = {
        'leadership': leadership_config,
        'ethics': ethics_config,
        'strategy': strategy_config,
        'design': design_config,
        'human_first': human_first_config,
        'social_good': social_good_config,
        'intergenerational': intergenerational_config,
    }

    # 5. Run assessment
    print(f"\n[ASSESS] Running comprehensive 7-pillar assessment...")
    assessor = HSIAssessment(
        system=system,
        config=complete_config,
        enable_lead=True
    )
    result = assessor.evaluate()
    print(f"         Assessment completed")

    # 6. Display results
    display_assessment_results(result)

    # 7. Export results
    print(f"\n[EXPORT] Exporting results...")
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    # Export to JSON
    json_path = output_dir / f"questy2_assessment_{timestamp}.json"
    export_to_json(result, str(json_path))

    # Export to Markdown
    md_path = output_dir / f"questy2_assessment_{timestamp}.md"
    export_to_markdown(result, str(md_path))

    print(f"\n[SUCCESS] Assessment workflow completed successfully!")
    print(f"\n[OUTPUT] Output files:")
    print(f"         - {json_path}")
    print(f"         - {md_path}")


if __name__ == "__main__":
    main()
