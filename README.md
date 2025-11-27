# HSI-Lens Framework

> **Responsible AI Leadership through Human-First, Social Good, and Intergenerational Impact**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

## Overview

The HSI-Lens Framework is a comprehensive Python library for implementing Responsible AI governance, assessment, and oversight. Built on the LEAD AI Framework and HSI principles, it provides tools for organizations to deploy AI systems that prioritize human dignity, social good, and long-term impact.

### Key Features

- **LEAD Framework Implementation**: Leadership, Ethics, AI Strategy, and Design with Inclusivity
- **HSI Lens Evaluation**: Automated assessments across Human-First, Social Good, and Intergenerational pillars
- **Risk & Bias Auditing**: Pre-deployment checks aligned with NIST AI RMF, ISO 42001, UNESCO, and OECD standards
- **Governance Tracking**: Built-in accountability, decision logging, and escalation pathways
- **Psychological Safety Controls**: Protections against emotional dependency, authority confusion, and compulsive use
- **Security Integration**: SAIF-aligned controls for AI systems
- **CLI Tools**: Command-line interface for assessments, audits, and reporting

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
from hsi_lens import HSIFramework, AISystem
from hsi_lens.assessments import HSIAssessment
from hsi_lens.validators import HumanFirstValidator

# Define your AI system
system = AISystem(
    name="Questy AI Assistant",
    description="User support chatbot for Web3 platform",
    category="user_engagement",
    risk_level="high"
)

# Initialize HSI Framework
hsi = HSIFramework()

# Run HSI Assessment
assessment = HSIAssessment(system)
result = assessment.evaluate()

print(f"Overall Score: {result.overall_score}")
print(f"Human-First: {result.human_first_score}")
print(f"Social Good: {result.social_good_score}")
print(f"Intergenerational: {result.intergenerational_score}")

# Check if system passes
if result.passes():
    print("✓ System approved for deployment")
else:
    print("✗ System requires remediation")
    for issue in result.issues:
        print(f"  - {issue}")
```

### CLI Usage

```bash
# Run HSI assessment
hsi assess --config my_ai_system.yaml

# Generate impact report
hsi report --system "Questy AI" --output report.pdf

# Run bias audit
hsi audit bias --model-path ./model --data-path ./data

# Check governance compliance
hsi governance check --framework NIST

# Generate Trust Center documentation
hsi trust-center generate --output ./trust-center
```

## Core Concepts

### The HSI Lens

The HSI Lens provides three evaluative dimensions:

1. **Human-First**: Prioritizes human empowerment, dignity, and agency
   - Data privacy and consent
   - Algorithmic fairness
   - Accessibility and inclusion
   - Human-in-the-loop safeguards
   - Psychological safety

2. **Social Good**: Benefits communities and prevents societal harm
   - Community impact assessment
   - Vulnerable population protection
   - Prevention of inequity and exclusion
   - Alignment with global standards

3. **Intergenerational Impact**: Long-term consequence modeling
   - Century-long thinking
   - Environmental sustainability
   - Systemic risk evaluation
   - Legacy and stewardship

### The LEAD Framework

Four governance pillars structure oversight:

1. **Leadership**: Clear accountability when AI acts
2. **Ethics**: Harm prevention before scaling
3. **AI Strategy**: Growth aligned with business reality
4. **Design with Inclusivity**: Universal benefit and protection

## Use Cases

The HSI-Lens Framework is designed for:

- **AI Product Teams**: Pre-deployment risk assessments
- **Governance Officers**: Compliance tracking and reporting
- **Ethics Committees**: Structured ethical evaluations
- **Security Teams**: AI-specific threat modeling
- **Executive Leadership**: Strategic oversight and decision support
- **Regulatory Compliance**: Alignment with NIST, ISO, UNESCO, OECD standards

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

Full documentation available at: [https://hsi-lens.readthedocs.io](https://hsi-lens.readthedocs.io)

- [Getting Started Guide](docs/getting-started.md)
- [API Reference](docs/api-reference.md)
- [HSI Assessment Guide](docs/hsi-assessment.md)
- [LEAD Framework Guide](docs/lead-framework.md)
- [Governance Playbook](docs/governance.md)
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

- **Documentation**: [https://hsi-lens.readthedocs.io](https://hsi-lens.readthedocs.io)
- **Issues**: [GitHub Issues](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/issues)
- **Discussions**: [GitHub Discussions](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/discussions)

## Acknowledgments

This framework was developed as part of MoveQuest's commitment to Responsible AI, implementing the LEAD AI Framework and HSI Lens methodology for century-long thinking and human-first AI governance.

---

**Built with century-long thinking. Designed for human flourishing.**
