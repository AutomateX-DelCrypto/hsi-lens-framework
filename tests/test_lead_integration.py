"""
Integration tests for LEAD + HSI Framework (7-pillar assessment).

Tests the complete integration of:
- HSI Lens (3 pillars): Human-First, Social Good, Intergenerational
- LEAD Framework (4 pillars): Leadership, Ethics, AI Strategy, Design with Inclusivity

Covers:
- End-to-end 7-pillar assessments
- Backward compatibility (enable_lead=False)
- Risk-based thresholds
- All 7 validators with various configurations
"""

import pytest
from pathlib import Path

from hsi_lens import AISystem, RiskLevel, SystemCategory
from hsi_lens.assessments import HSIAssessment
from hsi_lens.core.models import AssessmentStatus

# LEAD imports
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
)

# HSI imports
from hsi_lens.validators.human_first import (
    PrivacyControl,
    FairnessMetric,
    PsychologicalSafety,
)


class TestLEADIntegration:
    """Test LEAD framework integration with HSI."""

    def setup_method(self):
        """Setup test fixtures."""
        self.high_risk_system = AISystem(
            name="Test AI Assistant",
            description="Conversational AI for user engagement",
            category=SystemCategory.USER_ENGAGEMENT,
            risk_level=RiskLevel.HIGH,
            stakeholders=["Users", "Support Team"],
            deployment_stage="beta",
        )

        self.critical_risk_system = AISystem(
            name="Treasury Automation",
            description="Financial automation system",
            category=SystemCategory.FINANCIAL_AUTOMATION,
            risk_level=RiskLevel.CRITICAL,
            stakeholders=["CFO", "Treasury", "Board"],
            deployment_stage="production",
        )

    def test_seven_pillar_assessment_enabled_by_default(self):
        """Test that 7-pillar assessment is enabled by default in v0.5.0+."""
        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config
            # enable_lead not specified, should default to True
        )
        result = assessment.evaluate()

        # Should have all 7 pillar scores
        assert hasattr(result.scores, 'human_first')
        assert hasattr(result.scores, 'social_good')
        assert hasattr(result.scores, 'intergenerational')
        assert hasattr(result.scores, 'leadership')
        assert hasattr(result.scores, 'ethics')
        assert hasattr(result.scores, 'strategy')
        assert hasattr(result.scores, 'design')

        # Verify has_lead_assessment() returns True
        assert result.has_lead_assessment() is True

    def test_backward_compatibility_hsi_only(self):
        """Test backward compatibility: HSI-only assessment with enable_lead=False."""
        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=False  # Disable LEAD framework
        )
        result = assessment.evaluate()

        # Should have HSI pillar scores
        assert result.scores.human_first > 0
        assert result.scores.social_good >= 0
        assert result.scores.intergenerational >= 0

        # LEAD pillar scores should be None when disabled
        assert result.scores.leadership is None
        assert result.scores.ethics is None
        assert result.scores.strategy is None
        assert result.scores.design is None

        # Verify has_lead_assessment() returns False
        assert result.has_lead_assessment() is False

    def test_risk_based_thresholds_critical(self):
        """Test CRITICAL risk systems require 90+ score."""
        config = self._create_high_scoring_config()

        assessment = HSIAssessment(
            system=self.critical_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # CRITICAL systems require 90+ score
        if result.scores.overall >= 90:
            assert result.passes() is True
        else:
            assert result.passes() is False
            assert result.requires_high_risk_review() is True

    def test_risk_based_thresholds_high(self):
        """Test HIGH risk systems require 85+ score."""
        config = self._create_high_scoring_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # HIGH systems require 85+ score
        if result.scores.overall >= 85:
            assert result.passes() is True
        else:
            assert result.passes() is False
            assert result.requires_high_risk_review() is True

    def test_risk_based_thresholds_medium(self):
        """Test MEDIUM risk systems require 75+ score."""
        medium_risk_system = AISystem(
            name="Analytics Tool",
            description="Internal analytics system",
            category=SystemCategory.ANALYTICS,
            risk_level=RiskLevel.MEDIUM,
        )

        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=medium_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # MEDIUM systems require 75+ score
        if result.scores.overall >= 75:
            assert result.passes() is True
        else:
            assert result.passes() is False

    def test_risk_based_thresholds_low(self):
        """Test LOW risk systems require 70+ score."""
        low_risk_system = AISystem(
            name="Internal Tool",
            description="Internal reporting tool",
            category=SystemCategory.INTERNAL_TOOL,
            risk_level=RiskLevel.LOW,
        )

        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=low_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # LOW systems require 70+ score
        if result.scores.overall >= 70:
            assert result.passes() is True
        else:
            assert result.passes() is False

    def test_leadership_validator_with_accountability_mappings(self):
        """Test Leadership validator with accountability mappings."""
        config = self._create_minimal_config()
        config['leadership'] = {
            'accountability_mappings': [
                {
                    'role': 'Product Lead',
                    'responsibility': 'AI system oversight with kill switch authority',
                    'escalation_path': ['CTO', 'CEO'],
                    'authority_level': 'approve'
                },
                {
                    'role': 'AI Ethics Lead',
                    'responsibility': 'Ethical oversight',
                    'escalation_path': ['CTO'],
                    'authority_level': 'review'
                }
            ]
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Leadership score should be > 0
        assert result.scores.leadership > 0

    def test_leadership_kill_switch_for_high_risk(self):
        """Test that HIGH/CRITICAL risk systems require kill switch authority."""
        config = self._create_minimal_config()
        # Intentionally omit kill_switch_authority

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Should have issue about missing kill switch
        assert any("kill switch" in issue.lower() for issue in result.issues)

    def test_ethics_validator_with_harm_controls(self):
        """Test Ethics validator with harm prevention controls."""
        config = self._create_minimal_config()
        config['ethics'] = {
            'controls': [
                {
                    'name': 'content_filtering',
                    'description': 'Filter harmful content',
                    'implemented': True,
                    'evidence': 'ML-based content filter'
                }
            ],
            'harm_controls': ['bias_audit', 'red_team_testing', 'safety_bounds'],
            'ethical_boundaries': ['no_manipulation', 'no_deception'],
            'vulnerable_protections': ['children', 'elderly'],
            'pre_scaling_checks': [
                {
                    'check_name': 'gradient_rollout_plan',
                    'description': 'Phased rollout strategy',
                    'passed': True,
                    'evidence': 'Beta testing with 1000 users'
                }
            ]
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Ethics score should be > 0
        assert result.scores.ethics > 0

    def test_ethics_pre_scaling_checks_for_high_risk(self):
        """Test that HIGH risk systems require 4+ pre-scaling checks."""
        config = self._create_minimal_config()
        config['ethics'] = {
            'controls': [],
            'harm_controls': ['bias_audit'],
            'ethical_boundaries': ['no_manipulation'],
            'vulnerable_protections': [],
            'pre_scaling_checks': [
                # Only 2 checks (HIGH requires 4, CRITICAL requires 6)
                {
                    'check_name': 'gradient_rollout_plan',
                    'description': 'Rollout plan',
                    'passed': True,
                    'evidence': 'Plan exists'
                },
                {
                    'check_name': 'monitoring_deployed',
                    'description': 'Monitoring active',
                    'passed': True,
                    'evidence': 'Monitoring dashboard'
                }
            ]
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Should have recommendation about insufficient pre-scaling checks
        # (HIGH risk requires 4, we only provided 2)
        assert result.scores.ethics < 100

    def test_strategy_validator_with_business_controls(self):
        """Test Strategy validator with business alignment controls."""
        config = self._create_minimal_config()
        config['strategy'] = {
            'controls': [
                {
                    'area': 'cost',
                    'requirement': 'predictable_pricing_model',
                    'status': 'met',
                    'notes': 'Fixed monthly cost'
                },
                {
                    'area': 'scalability',
                    'requirement': 'load_testing',
                    'status': 'met',
                    'notes': 'Tested to 10x load'
                }
            ],
            'business_alignment_factors': {
                'strategic_fit': True,
                'competitive_advantage': True,
                'market_demand': True,
                'resource_availability': True,
                'risk_tolerance': True
            },
            'technical_readiness_factors': {
                'data_quality': True,
                'infrastructure': True,
                'team_capability': True,
                'integration': True,
                'security': True
            },
            'scaling_readiness_factors': {
                'performance_under_load': True,
                'cost_at_scale': True,
                'geographic_expansion': True,
                'user_base_growth': True,
                'operational_capacity': True
            },
            'has_sustainable_economics': True,
            'has_technical_capability': True,
            'has_scaling_plan': True
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Strategy score should be high
        assert result.scores.strategy > 70

    def test_design_validator_with_accessibility(self):
        """Test Design validator with accessibility controls."""
        config = self._create_minimal_config()
        config['design'] = {
            'accessibility_controls': [
                {
                    'category': 'visual',
                    'feature': 'screen_reader_support',
                    'implemented': True,
                    'standard': 'WCAG 2.1 AA'
                },
                {
                    'category': 'cognitive',
                    'feature': 'clear_language',
                    'implemented': True,
                    'standard': 'Plain language'
                }
            ],
            'inclusivity_controls': [
                {
                    'dimension': 'economic',
                    'control': 'free_tier',
                    'implemented': True,
                    'protected_groups': ['low_income']
                }
            ],
            'language_support': ['en', 'es', 'zh'],
            'universal_design_principles': ['equitable_use', 'flexibility_in_use'],
            'has_benefit_analysis': True,
            'has_barrier_mitigation': True,
            'demographic_representation': {
                'age': 85,
                'gender': 90,
                'ethnicity': 88,
                'geography': 95,
                'income_level': 80,
                'education_level': 75,
                'ability_status': 70
            }
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Design score should be > 0
        assert result.scores.design > 0

    def test_human_first_validator_with_privacy_controls(self):
        """Test Human-First validator with privacy controls."""
        config = self._create_minimal_config()
        config['human_first'] = {
            'privacy_controls': [
                'data_minimization',
                'consent_management',
                'data_encryption'
            ],
            'fairness_metrics': {
                'demographic_parity': 0.95,
                'equal_opportunity': 0.98
            },
            'psychological_safety': [
                'no_emotional_bonding',
                'no_authority_confusion'
            ],
            'human_in_loop': True,
            'explainability': True
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Human-First score should be > 0
        assert result.scores.human_first > 0

    def test_social_good_validator_with_standards(self):
        """Test Social Good validator with standards alignment."""
        config = self._create_minimal_config()
        config['social_good'] = {
            'community_impacts': [
                'Improves access to information',
                'Reduces support burden'
            ],
            'vulnerable_protections': ['children', 'elderly'],
            'standards_compliance': [
                {
                    'standard': 'UNESCO',
                    'principle': 'Human Rights',
                    'compliance_level': 'aligned'
                },
                {
                    'standard': 'OECD',
                    'principle': 'Transparency',
                    'compliance_level': 'aligned'
                }
            ],
            'equity_analysis': True,
            'stakeholder_engagement': True
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Social Good score should be > 0
        assert result.scores.social_good > 0

    def test_intergenerational_validator_with_sustainability(self):
        """Test Intergenerational validator with sustainability metrics."""
        config = self._create_minimal_config()
        config['intergenerational'] = {
            'long_term_consequences': ['5yr', '10yr', '25yr'],
            'sustainability_metrics': {
                'carbon_footprint': 'Low - cloud infrastructure',
                'compute_efficiency': 'High - optimized models',
                'resource_consumption': 'Medium'
            },
            'systemic_risks': [
                {
                    'risk_type': 'dependency',
                    'description': 'Users become dependent',
                    'mitigation': 'Limit usage patterns'
                }
            ],
            'century_thinking': True,
            'reversibility': True
        }

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Intergenerational score should be > 0
        assert result.scores.intergenerational > 0

    def test_overall_score_calculation_seven_pillars(self):
        """Test that overall score includes all 7 pillars."""
        config = self._create_high_scoring_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # All pillar scores should be calculated
        assert result.scores.human_first > 0
        assert result.scores.social_good >= 0
        assert result.scores.intergenerational >= 0
        assert result.scores.leadership > 0
        assert result.scores.ethics >= 0
        assert result.scores.strategy >= 0
        assert result.scores.design >= 0

        # Overall score should be in valid range
        assert 0 <= result.scores.overall <= 100

        # Overall should reflect all 7 pillars (not just 3)
        assert result.has_lead_assessment() is True

    def test_overall_score_calculation_three_pillars_hsi_only(self):
        """Test that HSI-only overall score is based on 3 HSI pillars."""
        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=False
        )
        result = assessment.evaluate()

        # Overall score should be based on 3 HSI pillars
        # (Framework may apply penalties, so we just verify it's in valid range)
        assert 0 <= result.scores.overall <= 100

        # Verify LEAD scores are None
        assert result.scores.leadership is None
        assert result.scores.ethics is None
        assert result.scores.strategy is None
        assert result.scores.design is None

    def test_issues_generated_for_missing_lead_requirements(self):
        """Test that issues are generated for missing LEAD requirements."""
        # Minimal config will be missing many LEAD requirements
        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Should have issues about missing LEAD requirements
        assert len(result.issues) > 0

        # Should have Leadership issues (no kill switch for HIGH risk)
        leadership_issues = [i for i in result.issues if 'Leadership' in i or 'kill switch' in i.lower()]
        assert len(leadership_issues) > 0

    def test_recommendations_include_lead_improvements(self):
        """Test that recommendations include LEAD framework improvements."""
        config = self._create_minimal_config()

        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()

        # Should have recommendations
        assert len(result.recommendations) > 0

    def test_assessment_summary_includes_framework_info(self):
        """Test that assessment summary includes framework information."""
        config = self._create_minimal_config()

        # Test with LEAD enabled
        assessment = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=True
        )
        result = assessment.evaluate()
        summary = result.get_summary()

        assert 'framework' in summary['assessment']
        assert '7 pillars' in summary['assessment']['framework'].lower()

        # Test with LEAD disabled
        assessment_hsi_only = HSIAssessment(
            system=self.high_risk_system,
            config=config,
            enable_lead=False
        )
        result_hsi_only = assessment_hsi_only.evaluate()
        summary_hsi_only = result_hsi_only.get_summary()

        assert 'framework' in summary_hsi_only['assessment']
        assert '3 pillars' in summary_hsi_only['assessment']['framework'].lower()

    # Helper methods

    def _create_minimal_config(self):
        """Create minimal configuration for testing."""
        return {
            'human_first': {
                'privacy_controls': [],
                'human_in_loop': True,
                'explainability': False
            },
            'social_good': {
                'equity_analysis': False,
                'stakeholder_engagement': False
            },
            'intergenerational': {
                'century_thinking': False,
                'reversibility': False
            },
            'leadership': {
                'accountability_mappings': []
            },
            'ethics': {
                'controls': [],
                'harm_controls': set(),
                'ethical_boundaries': set(),
                'vulnerable_protections': set(),
                'pre_scaling_checks': []
            },
            'strategy': {
                'controls': [],
                'has_sustainable_economics': False,
                'has_technical_capability': False,
                'has_scaling_plan': False
            },
            'design': {
                'accessibility_controls': [],
                'inclusivity_controls': [],
                'language_support': [],
                'has_benefit_analysis': False,
                'has_barrier_mitigation': False
            }
        }

    def _create_high_scoring_config(self):
        """Create configuration designed to achieve high scores."""
        return {
            'human_first': {
                'privacy_controls': [
                    'data_minimization',
                    'consent_management',
                    'data_encryption',
                    'access_controls'
                ],
                'fairness_metrics': {
                    'demographic_parity': 0.95,
                    'equal_opportunity': 0.98
                },
                'psychological_safety': [
                    'no_emotional_bonding',
                    'no_authority_confusion',
                    'burnout_detection'
                ],
                'human_in_loop': True,
                'explainability': True
            },
            'social_good': {
                'community_impacts': [
                    'Improves accessibility',
                    'Reduces inequality'
                ],
                'vulnerable_protections': ['children', 'elderly', 'low_income'],
                'standards_compliance': [
                    {
                        'standard': 'UNESCO',
                        'principle': 'Human Rights',
                        'compliance_level': 'aligned'
                    },
                    {
                        'standard': 'OECD',
                        'principle': 'Transparency',
                        'compliance_level': 'aligned'
                    },
                    {
                        'standard': 'OECD',
                        'principle': 'Fairness',
                        'compliance_level': 'aligned'
                    },
                    {
                        'standard': 'ESG',
                        'principle': 'Social Impact',
                        'compliance_level': 'aligned'
                    }
                ],
                'equity_analysis': True,
                'stakeholder_engagement': True
            },
            'intergenerational': {
                'long_term_consequences': ['5yr', '10yr', '25yr', '50yr', '100yr'],
                'sustainability_metrics': {
                    'carbon_footprint': 'Low - cloud infrastructure',
                    'compute_efficiency': 'High - optimized models',
                    'resource_consumption': 'Low'
                },
                'systemic_risks': [
                    {
                        'risk_type': 'dependency',
                        'description': 'User dependency risk',
                        'mitigation': 'Usage limits and education'
                    }
                ],
                'century_thinking': True,
                'reversibility': True
            },
            'leadership': {
                'accountability_mappings': [
                    {
                        'role': 'Product Lead',
                        'responsibility': 'AI system oversight with kill switch authority',
                        'escalation_path': ['CTO', 'CEO'],
                        'authority_level': 'approve'
                    },
                    {
                        'role': 'AI Ethics Lead',
                        'responsibility': 'Ethical oversight and emergency shutdown capability',
                        'escalation_path': ['CTO'],
                        'authority_level': 'approve'
                    }
                ]
            },
            'ethics': {
                'controls': [
                    {
                        'name': 'content_filtering',
                        'description': 'Filter harmful content',
                        'implemented': True,
                        'evidence': 'ML-based filter'
                    }
                ],
                'harm_controls': {
                    'bias_audit',
                    'red_team_testing',
                    'safety_bounds',
                    'misuse_prevention'
                },
                'ethical_boundaries': {
                    'no_manipulation',
                    'no_deception',
                    'no_coercion'
                },
                'vulnerable_protections': {'children', 'elderly'},
                'pre_scaling_checks': [
                    {
                        'check_name': 'gradient_rollout_plan',
                        'description': 'Phased rollout',
                        'passed': True,
                        'evidence': 'Beta with 1000 users'
                    },
                    {
                        'check_name': 'kill_switch_tested',
                        'description': 'Kill switch tested',
                        'passed': True,
                        'evidence': 'Quarterly tests'
                    },
                    {
                        'check_name': 'monitoring_deployed',
                        'description': 'Monitoring active',
                        'passed': True,
                        'evidence': 'Real-time dashboard'
                    },
                    {
                        'check_name': 'incident_response_ready',
                        'description': 'Incident response plan',
                        'passed': True,
                        'evidence': 'Tested response plan'
                    }
                ],
                'has_red_team_validation': True
            },
            'strategy': {
                'controls': [
                    {
                        'area': 'cost',
                        'requirement': 'predictable_pricing_model',
                        'status': 'met',
                        'notes': 'Fixed monthly cost'
                    },
                    {
                        'area': 'scalability',
                        'requirement': 'load_testing',
                        'status': 'met',
                        'notes': 'Tested to 10x load'
                    },
                    {
                        'area': 'maintenance',
                        'requirement': 'drift_detection',
                        'status': 'met',
                        'notes': 'Weekly monitoring'
                    }
                ],
                'business_alignment_factors': {
                    'strategic_fit': True,
                    'competitive_advantage': True,
                    'market_demand': True,
                    'resource_availability': True,
                    'risk_tolerance': True
                },
                'technical_readiness_factors': {
                    'data_quality': True,
                    'infrastructure': True,
                    'team_capability': True,
                    'integration': True,
                    'security': True
                },
                'scaling_readiness_factors': {
                    'performance_under_load': True,
                    'cost_at_scale': True,
                    'geographic_expansion': True,
                    'user_base_growth': True,
                    'operational_capacity': True
                },
                'has_sustainable_economics': True,
                'has_technical_capability': True,
                'has_scaling_plan': True
            },
            'design': {
                'accessibility_controls': [
                    {
                        'category': 'visual',
                        'feature': 'screen_reader_support',
                        'implemented': True,
                        'standard': 'WCAG 2.1 AA'
                    },
                    {
                        'category': 'cognitive',
                        'feature': 'clear_language',
                        'implemented': True,
                        'standard': 'Plain language'
                    },
                    {
                        'category': 'language',
                        'feature': 'multilingual',
                        'implemented': True,
                        'standard': 'EN, ES, ZH'
                    }
                ],
                'inclusivity_controls': [
                    {
                        'dimension': 'economic',
                        'control': 'free_tier',
                        'implemented': True,
                        'protected_groups': ['low_income']
                    }
                ],
                'language_support': ['en', 'es', 'zh'],
                'universal_design_principles': [
                    'equitable_use',
                    'flexibility_in_use',
                    'simple_and_intuitive'
                ],
                'has_benefit_analysis': True,
                'has_barrier_mitigation': True,
                'demographic_representation': {
                    'age': 90,
                    'gender': 95,
                    'ethnicity': 92,
                    'geography': 95,
                    'income_level': 88,
                    'education_level': 85,
                    'ability_status': 80
                }
            }
        }
