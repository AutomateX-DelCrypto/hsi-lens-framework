# HSI-Lens Framework

> **Responsible AI Leadership through 7-Pillar Assessment: HSI Lens + LEAD Framework**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Version](https://img.shields.io/badge/version-0.5.0-green.svg)](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/releases)

## Overview

The HSI-Lens Framework is a comprehensive Python library for implementing Responsible AI governance, assessment, and oversight through **7-pillar evaluation**. By integrating the **HSI Lens** (Human-First, Social Good, Intergenerational Impact) with the **LEAD AI Framework** (Leadership, Ethics, AI Strategy, Design with Inclusivity), it provides tools for organizations to deploy AI systems that prioritize human dignity, social good, and long-term impact.

**Version 0.5.0** introduces full LEAD framework integration, enabling comprehensive governance assessments for AI systems across all risk levels (CRITICAL, HIGH, MEDIUM, LOW).

### Key Features

- **7-Pillar Assessment**: Integrated HSI + LEAD evaluation framework for comprehensive AI governance
- **LEAD Framework Implementation**: Leadership accountability, Ethics safeguards, AI Strategy alignment, Design with Inclusivity
- **HSI Lens Evaluation**: Automated assessments across Human-First, Social Good, and Intergenerational pillars
- **Risk-Based Governance**: Different requirements for CRITICAL (90+), HIGH (85+), MEDIUM (75+), and LOW (70+) risk systems
- **Backward Compatible**: Support for HSI-only (3-pillar) assessments via `enable_lead` toggle
- **Risk & Bias Auditing**: Pre-deployment checks aligned with NIST AI RMF, ISO 42001, UNESCO, and OECD standards
- **Governance Tracking**: Built-in accountability, decision logging, and escalation pathways
- **Psychological Safety Controls**: Protections against emotional dependency, authority confusion, and compulsive use
- **Security Integration**: SAIF-aligned controls for AI systems
- **CLI Tools**: Command-line interface for assessments, audits, and reporting with LEAD support

## Installation

### From PyPI (once published)

```bash
pip install hsi-lens
```

### From Source

```bash
git clone https://github.com/AutomateX-DelCrypto/hsi-lens-framework.git
cd hsi-lens-framework
pip install -e .
```

### With Development Dependencies

```bash
pip install -e ".[dev]"
```

## Quick Start

### Python API

```python
from hsi_lens import HSIFramework, AISystem, RiskLevel, SystemCategory
from hsi_lens.assessments import HSIAssessment

# Define your AI system
system = AISystem(
    name="Questy AI Assistant",
    description="User support chatbot for Web3 platform",
    category=SystemCategory.USER_ENGAGEMENT,
    risk_level=RiskLevel.HIGH
)

# Load configuration from YAML (or build programmatically)
import yaml
with open('my_ai_system.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Run 7-pillar HSI + LEAD assessment (default in v0.5.0+)
assessment = HSIAssessment(
    system=system,
    config=config,
    enable_lead=True  # Enable LEAD framework (default: True)
)
result = assessment.evaluate()

# View all 7 pillar scores
print(f"Overall Score: {result.scores.overall:.2f}/100")
print("\nHSI Lens:")
print(f"  Human-First: {result.scores.human_first:.2f}/100")
print(f"  Social Good: {result.scores.social_good:.2f}/100")
print(f"  Intergenerational: {result.scores.intergenerational:.2f}/100")
print("\nLEAD Framework:")
print(f"  Leadership: {result.scores.leadership:.2f}/100")
print(f"  Ethics: {result.scores.ethics:.2f}/100")
print(f"  AI Strategy: {result.scores.strategy:.2f}/100")
print(f"  Design Inclusivity: {result.scores.design:.2f}/100")

# Check if system passes (risk-based thresholds)
if result.passes():
    print("\n✓ System approved for deployment")
else:
    print("\n✗ System requires remediation")
    for issue in result.issues:
        print(f"  - {issue}")

# For backward compatibility, run HSI-only (3-pillar) assessment
hsi_only_assessment = HSIAssessment(
    system=system,
    config=config,
    enable_lead=False  # Disable LEAD framework
)
```

### CLI Usage

```bash
# Run 7-pillar HSI + LEAD assessment (default in v0.5.0+)
hsi-lens assess --config my_ai_system.yaml --output assessment_report.json

# Run assessment with different output formats
hsi-lens assess --config my_ai_system.yaml --format yaml --output report.yaml
hsi-lens assess --config my_ai_system.yaml --format text --output report.txt

# Run HSI-only assessment (3 pillars, disable LEAD framework)
hsi-lens assess --config my_ai_system.yaml --hsi-only

# Explicitly enable/disable LEAD framework
hsi-lens assess --config my_ai_system.yaml --enable-lead    # Enable LEAD (default)
hsi-lens assess --config my_ai_system.yaml --no-lead        # Disable LEAD

# Generate Trust Center report
hsi-lens report --system "Questy AI" --output report.md --format markdown

# Check governance compliance
hsi-lens governance --framework NIST

# Generate Trust Center documentation
hsi-lens trust-center --output ./trust-center
```

### Example Configurations

The framework includes comprehensive example configurations for different system types and risk levels:

**HIGH Risk System - Conversational AI:**
```bash
# See: examples/movequest_questy2_complete.yaml
hsi-lens assess --config examples/movequest_questy2_complete.yaml --output questy_assessment.json
```

**CRITICAL Risk System - Financial Automation:**
```bash
# See: examples/blockchain_treasury_automation.yaml
hsi-lens assess --config examples/blockchain_treasury_automation.yaml --output treasury_assessment.json
```

For complete working examples with Python scripts, see:
- `examples/movequest_complete_assessment.py` - Full 7-pillar assessment workflow
- `examples/movequest_questy2_complete.yaml` - HIGH risk conversational AI configuration
- `examples/blockchain_treasury_automation.yaml` - CRITICAL risk financial system configuration

## Core Concepts

### 7-Pillar Assessment: HSI Lens + LEAD Framework

The HSI-Lens Framework evaluates AI systems through **7 integrated pillars**, combining human-centered foundations (HSI Lens) with operational excellence (LEAD Framework):

#### HSI Lens (Human-Centered Foundations)

Three pillars that establish the ethical and social foundation:

1. **Human-First**: Prioritizes human empowerment, dignity, and agency
   - Data privacy and consent
   - Algorithmic fairness
   - Accessibility and inclusion
   - Human-in-the-loop safeguards
   - Psychological safety (emotional dependency, authority confusion, burnout protection)

2. **Social Good**: Benefits communities and prevents societal harm
   - Community impact assessment
   - Vulnerable population protection
   - Prevention of inequity and exclusion
   - Alignment with global standards (UNESCO, OECD, ESG)

3. **Intergenerational Impact**: Long-term consequence modeling
   - Century-long thinking (5yr, 10yr, 25yr, 50yr, 100yr horizons)
   - Environmental sustainability (carbon footprint, compute efficiency)
   - Systemic risk evaluation
   - Legacy and stewardship

#### LEAD Framework (Operational Excellence)

Four pillars that ensure practical governance and scalability:

4. **Leadership**: Clear accountability when AI acts
   - Accountability mappings with escalation paths
   - Kill switch authority (required for CRITICAL/HIGH risk systems)
   - Decision boundaries defining AI autonomy limits
   - Clear roles and responsibilities

5. **Ethics**: Harm prevention before scaling
   - Ethical controls and harm prevention measures
   - Pre-scaling safety checks (6 required for CRITICAL, 4 for HIGH)
   - Vulnerable population protections
   - Red team validation and adversarial testing

6. **AI Strategy**: Growth aligned with business reality
   - Cost predictability and ROI tracking
   - Scalability and performance under load
   - Maintenance and model drift detection
   - Business and mission alignment

7. **Design with Inclusivity**: Universal benefit and protection
   - Accessibility controls (WCAG 2.1 compliance)
   - Inclusivity across dimensions (economic, geographic, technical, cognitive)
   - Universal design principles
   - Demographic representation and barrier mitigation

### Risk-Based Scoring Thresholds

Different risk levels require different minimum scores:

- **CRITICAL** (financial systems, safety-critical): 90+ overall score
- **HIGH** (user engagement, decision support): 85+ overall score
- **MEDIUM** (analytics, reporting): 75+ overall score
- **LOW** (internal tools, non-user-facing): 70+ overall score

### Backward Compatibility

Version 0.5.0 maintains full backward compatibility with v0.1.0:

- **HSI-only mode** (`enable_lead=False`): Runs 3-pillar assessment (Human-First, Social Good, Intergenerational)
- **Full mode** (`enable_lead=True`, default): Runs complete 7-pillar assessment

This allows existing code to continue working while enabling new capabilities.

## Use Cases

The HSI-Lens Framework is designed for:

- **AI Product Teams**: Pre-deployment risk assessments with 7-pillar evaluation
- **Governance Officers**: Compliance tracking and reporting across all pillars
- **Ethics Committees**: Structured ethical evaluations with harm prevention checks
- **Security Teams**: AI-specific threat modeling and kill switch protocols
- **Executive Leadership**: Strategic oversight and decision support with accountability mapping
- **Regulatory Compliance**: Alignment with NIST, ISO, UNESCO, OECD standards
- **Financial Systems**: CRITICAL risk assessment for treasury automation and DeFi protocols
- **User-Facing AI**: HIGH risk assessment for conversational AI and recommendation systems
- **Trust & Safety Teams**: Pre-scaling safety checks and red team validation

## Standards Alignment

This framework aligns with:

- **NIST AI Risk Management Framework (RMF)**
- **ISO/IEC 42001** (AI Management System)
- **UNESCO Recommendation on Ethics of AI**
- **OECD AI Principles**
- **Google Secure AI Framework (SAIF)**
- **ESG Social Standards**

## Architecture

```
hsi-lens-framework/
├── hsi_lens/
│   ├── core/           # Core framework components
│   ├── lead/           # LEAD framework implementation
│   ├── validators/     # HSI pillar validators
│   ├── assessments/    # Impact assessments
│   ├── governance/     # Governance tracking
│   ├── utils/          # Utilities and helpers
│   └── cli/            # Command-line interface
├── tests/              # Test suite
├── examples/           # Usage examples
└── docs/               # Documentation
```

## Documentation

Full documentation available in the [docs folder](docs/)

- [Quick Start Guide](docs/quickstart.md)
- [Installation Guide](docs/installation.md)
- [Examples](examples/)

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

Apache License 2.0 - See [LICENSE](LICENSE) for details.

## Citation

If you use the HSI-Lens Framework in your research or organization, please cite:

```bibtex
@software{hsi_lens_2025,
  title = {HSI-Lens Framework: Responsible AI Leadership},
  author = {Crawford, Del and Moren, Pamela},
  year = {2025},
  url = {https://github.com/AutomateX-DelCrypto/hsi-lens-framework}
}
```

## Support

- **Documentation**: [GitHub Docs](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/tree/main/docs)
- **Issues**: [GitHub Issues](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/issues)
- **Discussions**: [GitHub Discussions](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/discussions)

## Acknowledgments

This framework was developed as part of MoveQuest's commitment to Responsible AI, implementing the LEAD AI Framework and HSI Lens methodology for century-long thinking and human-first AI governance.

---

**Built with century-long thinking. Designed for human flourishing.**
