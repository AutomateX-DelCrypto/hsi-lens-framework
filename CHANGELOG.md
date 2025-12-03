# Changelog

All notable changes to the HSI-Lens Framework will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.0] - 2025-12-02

### Major Features

- **7-Pillar Assessment Framework**: Complete integration of LEAD AI Principles with HSI Lens
  - HSI Lens (3 pillars): Human-First, Social Good, Intergenerational Impact
  - LEAD Framework (4 pillars): Leadership, Ethics, AI Strategy, Design with Inclusivity
  - Unified assessment system evaluates all 7 dimensions by default

### Added

#### LEAD Framework Integration

- **Leadership Validator** (`hsi_lens/lead/leadership.py`)
  - Accountability mapping with role definitions and escalation paths
  - Kill switch authority tracking (required for CRITICAL/HIGH risk systems)
  - Decision boundary enforcement
  - Authority level validation (approve/review/inform)

- **Ethics Validator** (`hsi_lens/lead/ethics.py`)
  - Ethical controls framework with implementation tracking
  - Harm prevention controls (bias_audit, red_team_testing, safety_bounds, etc.)
  - Ethical boundaries enforcement (no_manipulation, no_deception, no_coercion, etc.)
  - Pre-scaling safety checks (gradient_rollout_plan, kill_switch_tested, monitoring_deployed, etc.)
  - Vulnerable population protections
  - Red team validation support
  - Risk-based requirements (6 checks for CRITICAL, 4 for HIGH risk systems)

- **AI Strategy Validator** (`hsi_lens/lead/strategy.py`)
  - Strategic controls across cost, scalability, maintenance, and alignment areas
  - Business alignment factors (strategic_fit, competitive_advantage, market_demand, etc.)
  - Technical readiness factors (data_quality, infrastructure, team_capability, etc.)
  - Scaling readiness factors (performance_under_load, cost_at_scale, etc.)
  - ROI and risk exposure tracking
  - Sustainable economics validation

- **Design with Inclusivity Validator** (`hsi_lens/lead/design.py`)
  - Accessibility controls with WCAG 2.1 compliance tracking
  - Inclusivity controls across economic, geographic, technical, and cognitive dimensions
  - Universal design principles (equitable_use, flexibility_in_use, simple_and_intuitive, etc.)
  - Cultural dimensions (language_localization, regional_context, currency_and_units)
  - Demographic representation scoring (age, gender, ethnicity, geography, income, education, ability)
  - Language support validation
  - Barrier identification and mitigation tracking

#### Core Framework Enhancements

- **Enhanced Assessment System**
  - `enable_lead` parameter for toggling LEAD framework (default: True in v0.5.0)
  - Backward compatibility: HSI-only mode when `enable_lead=False`
  - Updated scoring system weights all 7 pillars equally
  - Framework-aware issue and recommendation generation

- **Risk-Based Governance Thresholds**
  - CRITICAL risk: 90+ overall score required
  - HIGH risk: 85+ overall score required
  - MEDIUM risk: 75+ overall score required
  - LOW risk: 70+ overall score required

- **Enhanced Core Models** (`hsi_lens/core/models.py`)
  - `HSIScore` now includes leadership, ethics, strategy, and design scores
  - `AssessmentResult.has_lead_assessment()` method to detect 7-pillar mode
  - Enhanced metadata tracking for all 7 pillar details

#### CLI Enhancements

- Updated CLI version to 0.5.0
- New assessment flags:
  - `--hsi-only`: Run HSI-only assessment (3 pillars)
  - `--enable-lead / --no-lead`: Explicitly toggle LEAD framework
- Enhanced output formatting for 7-pillar results:
  - Grouped display (HSI Lens vs LEAD Framework)
  - All 7 pillar scores shown in table format
  - Framework identification in reports ("7 pillars" vs "3 pillars")
- Updated Trust Center templates to describe 7-pillar framework

#### Examples and Documentation

- **Complete Assessment Example** (`examples/movequest_complete_assessment.py`)
  - 600+ line working example demonstrating full 7-pillar assessment workflow
  - YAML configuration parsing for all 7 pillars
  - Multi-format export (JSON, YAML, Markdown)
  - Comprehensive error handling and validation

- **HIGH Risk System Example** (`examples/movequest_questy2_complete.yaml`)
  - Conversational AI configuration (Questy 2.0)
  - Complete 7-pillar configuration with 5 accountability mappings
  - 4 pre-scaling checks for HIGH risk system
  - Beta deployment stage example

- **CRITICAL Risk System Example** (`examples/blockchain_treasury_automation.yaml`)
  - Financial automation system configuration
  - 6 accountability mappings including CFO, Treasurer, Compliance Officer
  - Kill switch authority with activation triggers
  - Transaction limits and decision boundaries
  - 6 pre-scaling checks for CRITICAL risk system
  - Production deployment example

- **Enhanced README**
  - 7-pillar framework documentation
  - Updated quick start examples with `enable_lead` parameter
  - New CLI usage examples showing LEAD flags
  - Risk-based threshold documentation
  - Backward compatibility section
  - Links to both example YAML configurations

#### Testing

- **Integration Test Suite** (`tests/test_lead_integration.py`)
  - 20 comprehensive integration tests
  - 7-pillar assessment validation
  - Backward compatibility testing (HSI-only mode)
  - Risk-based threshold testing for all risk levels
  - Individual validator testing for all 7 pillars
  - Overall score calculation verification
  - Issue and recommendation generation testing

### Changed

- **Default Behavior**: LEAD framework now enabled by default (`enable_lead=True`)
- **Assessment Scoring**: Overall score now calculated from 7 pillars when LEAD enabled (was 3)
- **CLI Description**: Updated to emphasize 7-pillar assessment
- **Framework Identification**: All reports and outputs now indicate "7 pillars" vs "3 pillars"

### Backward Compatibility

- **HSI-Only Mode**: Existing v0.1.0 code continues to work with `enable_lead=False`
- **3-Pillar Assessment**: Original HSI Lens functionality fully preserved
- **Configuration Format**: Existing YAML configs work without LEAD sections (will score 0 for LEAD pillars)

### Standards Alignment

All 7 pillars aligned with:
- NIST AI Risk Management Framework (RMF)
- ISO/IEC 42001 (AI Management System)
- UNESCO Recommendation on Ethics of AI
- OECD AI Principles
- Google Secure AI Framework (SAIF)
- ESG Social Standards

### Documentation

- Updated README with 7-pillar framework explanation
- New CLI command documentation
- Example YAML configuration documentation
- Integration testing documentation

### Technical Details

- **Architecture**: LEAD validators integrated alongside HSI validators
- **Scoring**: Equal weighting across all 7 pillars (each contributes ~14.3% to overall score)
- **Configuration**: YAML-based with optional LEAD sections
- **Export Formats**: JSON, YAML, Markdown, Text (all support 7-pillar output)

## [0.1.0] - 2025-11-27

### Added

- Initial release of HSI-Lens Framework
- Core HSI Lens implementation with three pillars:
  - Human-First validator
  - Social Good validator
  - Intergenerational Impact validator
- LEAD AI Framework implementation:
  - Leadership pillar (accountability and oversight)
  - Ethics pillar (harm prevention)
  - AI Strategy pillar (sustainable growth alignment)
  - Design with Inclusivity pillar (universal access)
- Comprehensive assessment system
  - Pre-deployment impact assessments
  - Privacy Impact Assessment (PIA)
  - Security Impact Assessment
  - Bias and Fairness Assessment
  - Societal Impact Assessment
- Governance and tracking capabilities
  - Governance decision tracking
  - Audit logging
  - Incident reporting
- Command-line interface (CLI)
  - Assessment commands
  - Trust Center generation
  - Governance compliance checking
- Standards alignment with:
  - NIST AI Risk Management Framework
  - ISO/IEC 42001
  - UNESCO Ethics of AI
  - OECD AI Principles
  - Google SAIF (Secure AI Framework)
  - ESG Social Standards
- Complete test suite
- Documentation and examples
- Example configurations for AI systems

### Core Features

- AI system registration and tracking
- Multi-dimensional HSI scoring (0-100)
- Risk-based assessment thresholds
- Automated recommendation generation
- Trust Center report generation
- Export capabilities (JSON, YAML, Markdown)

### Documentation

- README with quick start
- Installation guide
- Quick start guide
- API reference structure
- Contributing guidelines
- Example implementations
- YAML configuration templates

### Examples

- Basic assessment example
- Questy AI Assistant configuration
- Governance tracking example
- CLI usage examples

[Unreleased]: https://github.com/AutomateX-DelCrypto/hsi-lens-framework/compare/v0.5.0...HEAD
[0.5.0]: https://github.com/AutomateX-DelCrypto/hsi-lens-framework/compare/v0.1.0...v0.5.0
[0.1.0]: https://github.com/AutomateX-DelCrypto/hsi-lens-framework/releases/tag/v0.1.0
