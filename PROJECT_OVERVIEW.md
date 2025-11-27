# HSI-Lens Framework - Project Overview

## What is HSI-Lens?

The HSI-Lens Framework is a production-ready Python library for implementing **Responsible AI governance, assessment, and oversight**. It operationalizes the principles outlined in the MoveQuest Responsible AI Leadership Blueprint through code.

Built on two core frameworks:
- **HSI Lens**: Human-First, Social Good, Intergenerational Impact
- **LEAD Framework**: Leadership, Ethics, AI Strategy, Design with Inclusivity

## Project Structure

```
hsi-lens-framework/
├── hsi_lens/                   # Main package
│   ├── __init__.py            # Package initialization
│   ├── core/                  # Core framework
│   │   ├── __init__.py
│   │   ├── framework.py       # Main HSIFramework class
│   │   └── models.py          # Data models (AISystem, HSIScore, etc.)
│   ├── lead/                  # LEAD Framework pillars
│   │   ├── __init__.py
│   │   ├── leadership.py      # Leadership validator
│   │   ├── ethics.py          # Ethics validator
│   │   ├── strategy.py        # AI Strategy validator
│   │   └── design.py          # Design with Inclusivity validator
│   ├── validators/            # HSI pillar validators
│   │   ├── __init__.py
│   │   ├── human_first.py     # Human-First validator
│   │   ├── social_good.py     # Social Good validator
│   │   └── intergenerational.py # Intergenerational validator
│   ├── assessments/           # Assessment system
│   │   ├── __init__.py
│   │   ├── hsi_assessment.py  # Complete HSI assessment
│   │   └── impact_assessment.py # PIA, Security, Bias assessments
│   ├── governance/            # Governance tracking
│   │   ├── __init__.py
│   │   ├── tracker.py         # Governance decision tracking
│   │   └── audit_log.py       # Audit trail system
│   ├── cli/                   # Command-line interface
│   │   ├── __init__.py
│   │   └── main.py            # CLI commands
│   └── utils/                 # Utility functions
│       └── __init__.py
├── tests/                     # Test suite
│   ├── __init__.py
│   ├── test_core.py          # Core framework tests
│   ├── test_validators.py    # Validator tests
│   └── test_assessment.py    # Assessment tests
├── examples/                  # Usage examples
│   ├── basic_assessment.py   # Basic usage example
│   ├── questy_assessment.yaml # Questy configuration
│   └── governance_tracking.py # Governance example
├── docs/                      # Documentation
│   ├── quickstart.md         # Quick start guide
│   └── installation.md       # Installation guide
├── pyproject.toml            # Project configuration
├── setup.py                  # Setup script
├── README.md                 # Main documentation
├── LICENSE                   # Apache 2.0 license
├── CONTRIBUTING.md           # Contribution guidelines
├── CHANGELOG.md              # Version history
├── .gitignore               # Git ignore rules
├── MANIFEST.in              # Package manifest
├── requirements.txt         # Core dependencies
└── requirements-dev.txt     # Development dependencies
```

## Key Features

### 1. HSI Lens Assessment (Three Pillars)

**Human-First**: Validates privacy, fairness, psychological safety, human-in-the-loop
- Privacy and consent controls
- Fairness metrics across demographics
- Psychological safety protections
- Human oversight requirements

**Social Good**: Validates community impact, vulnerable protections, standards alignment
- Community impact assessment
- Vulnerable population safeguards
- UNESCO, OECD, ESG compliance

**Intergenerational**: Validates long-term thinking, sustainability, systemic risk
- Century-long consequence modeling
- Environmental sustainability metrics
- Systemic risk assessment

### 2. LEAD Framework (Four Pillars)

**Leadership**: Clear accountability when AI acts
**Ethics**: Harm prevention before scaling
**AI Strategy**: Growth aligned with business reality
**Design with Inclusivity**: Universal benefit and protection

### 3. Comprehensive Governance

- Governance decision tracking
- Audit logging with full trail
- Incident reporting and management
- Trust Center report generation

### 4. Standards Alignment

- NIST AI Risk Management Framework
- ISO/IEC 42001
- UNESCO Ethics of AI
- OECD AI Principles
- Google SAIF
- ESG Social Standards

## Quick Installation

```bash
# Install from source
cd hsi-lens-framework
pip install -e .

# Or with development tools
pip install -e ".[dev]"
```

## Quick Usage

### Python API

```python
from hsi_lens import AISystem, RiskLevel, SystemCategory
from hsi_lens.assessments import HSIAssessment

# Define system
system = AISystem(
    name="My AI Assistant",
    description="Customer support chatbot",
    category=SystemCategory.USER_ENGAGEMENT,
    risk_level=RiskLevel.HIGH
)

# Run assessment
assessment = HSIAssessment(system)
result = assessment.evaluate()

# Check results
print(f"Score: {result.scores.overall}/100")
print(f"Status: {result.status.value}")
```

### CLI

```bash
# Run assessment from config
hsi assess --config system.yaml --output report.json

# Generate Trust Center
hsi trust-center --output ./trust-center

# Check governance compliance
hsi governance --framework NIST
```

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# With coverage
pytest --cov=hsi_lens --cov-report=html

# Specific test file
pytest tests/test_core.py
```

## Publishing to GitHub

### Initial Setup

```bash
cd hsi-lens-framework

# Initialize git (if not already done)
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial release: HSI-Lens Framework v0.1.0

- Complete HSI Lens implementation (Human-First, Social Good, Intergenerational)
- LEAD Framework (Leadership, Ethics, AI Strategy, Design)
- Assessment system with impact assessments
- Governance tracking and audit logging
- CLI interface
- Examples and comprehensive test suite
- Standards alignment: NIST, ISO, UNESCO, OECD, SAIF, ESG"

# Add remote
git remote add origin https://github.com/AutomateX-DelCrypto/hsi-lens-framework.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Publishing to PyPI (Optional)

```bash
# Install build tools
pip install build twine

# Build distribution
python -m build

# Upload to PyPI (requires account)
twine upload dist/*
```

## Use Cases

### 1. Pre-Deployment Assessment
Assess AI systems before deployment with comprehensive checks across all HSI pillars.

### 2. Governance Oversight
Track all governance decisions with full audit trail and incident management.

### 3. Compliance Reporting
Generate Trust Center reports aligned with global standards.

### 4. Continuous Monitoring
Ongoing assessment and monitoring of deployed AI systems.

## Real-World Example: Questy 2.0

The framework includes a complete configuration example for MoveQuest's Questy 2.0 AI Assistant:

- See `examples/questy_assessment.yaml` for full configuration
- Demonstrates high-risk user engagement system assessment
- Shows psychological safety controls, privacy compliance, community impact

## Architecture Highlights

### Modular Design
- Each validator is independent
- Mix and match assessments as needed
- Extend with custom validators

### Risk-Based Thresholds
- Different scoring thresholds by risk level
- Critical systems require 90+ scores
- Low-risk systems require 70+ scores

### Comprehensive Data Models
- Type-safe with Pydantic
- Validated at runtime
- Easy serialization (JSON, YAML)

### CLI + API
- Use programmatically in Python
- Use via command-line for operations
- Export reports in multiple formats

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

Apache License 2.0 - See [LICENSE](LICENSE)

## Citation

```bibtex
@software{hsi_lens_2025,
  title = {HSI-Lens Framework: Responsible AI Leadership},
  author = {Crawford, Del and Moren, Pamela},
  year = {2025},
  url = {https://github.com/AutomateX-DelCrypto/hsi-lens-framework}
}
```

## Contact

- **Issues**: https://github.com/AutomateX-DelCrypto/hsi-lens-framework/issues
- **Discussions**: https://github.com/AutomateX-DelCrypto/hsi-lens-framework/discussions
- **Email**: contact@xautomatex.com

---

**Built with century-long thinking. Designed for human flourishing.**
