# Quick Start Guide

Get started with the HSI-Lens Framework in 5 minutes.

## Installation

```bash
pip install hsi-lens
```

Or install from source:

```bash
git clone https://github.com/movequest/hsi-lens-framework.git
cd hsi-lens-framework
pip install -e .
```

## Basic Usage

### 1. Create an AI System

```python
from hsi_lens import AISystem, RiskLevel, SystemCategory

system = AISystem(
    name="My AI Assistant",
    description="Chatbot for customer support",
    category=SystemCategory.USER_ENGAGEMENT,
    risk_level=RiskLevel.MEDIUM,
    stakeholders=["users", "support_team"],
    deployment_stage="development"
)
```

### 2. Run HSI Assessment

```python
from hsi_lens.assessments import HSIAssessment

# Run assessment
assessment = HSIAssessment(system)
result = assessment.evaluate()

# Check results
print(f"Overall Score: {result.scores.overall}/100")
print(f"Status: {result.status.value}")

if result.passes():
    print("✓ System approved for deployment")
else:
    print("✗ System requires remediation")
    for issue in result.issues:
        print(f"  - {issue}")
```

### 3. Track Governance

```python
from hsi_lens import HSIFramework

# Initialize framework
framework = HSIFramework()

# Register system
framework.register_system(system)

# Record assessment
framework.record_assessment(result)

# Generate trust report
report = framework.generate_trust_report()
print(f"Total Systems: {report['systems']['total']}")
print(f"Pass Rate: {report['assessments']['pass_rate']}%")
```

## CLI Usage

### Run Assessment

```bash
hsi assess --config my_system.yaml --output report.json
```

### Generate Trust Center

```bash
hsi trust-center --output ./trust-center
```

### Check Compliance

```bash
hsi governance --framework NIST
```

## Configuration File

Create `my_system.yaml`:

```yaml
name: "My AI System"
description: "System description"
category: "user_engagement"
risk_level: "high"
deployment_stage: "beta"

assessment_config:
  human_first:
    human_in_loop: true
    explainability: true
  social_good:
    equity_analysis: true
  intergenerational:
    century_thinking: false
```

## Next Steps

- Explore [Examples](../examples/)
- Read the [Installation Guide](installation.md)
- Check the main [README](../README.md)

## Common Patterns

### High-Risk System Assessment

```python
from hsi_lens.validators.human_first import PrivacyControl

# Configure privacy controls
privacy_controls = [
    PrivacyControl(control="data_minimization", implemented=True),
    PrivacyControl(control="consent_management", implemented=True),
]

# Run detailed assessment
config = {
    "human_first": {
        "privacy_controls": privacy_controls,
        "human_in_loop": True,
        "explainability": True,
    }
}

assessment = HSIAssessment(system, config)
result = assessment.evaluate()
```

### Governance Tracking

```python
from hsi_lens.governance import GovernanceTracker

tracker = GovernanceTracker()

# Record decision
tracker.record_decision(
    decision_id="DEC-001",
    system_name="My AI System",
    decision_type="deployment_approval",
    decision="Approved with conditions",
    approvers=["CTO", "AI Ethics Lead"],
    rationale="Meets HSI requirements"
)
```

### Incident Reporting

```python
from hsi_lens.core.models import IncidentReport

incident = IncidentReport(
    system_name="My AI System",
    incident_type="bias",
    severity=RiskLevel.MEDIUM,
    description="Detected bias in recommendations",
    impact="Affected 100 users",
    reported_by="QA Team"
)

framework.report_incident(incident)
```

## Support

- [Documentation](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/tree/main/docs)
- [GitHub Issues](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/issues)
- [Discussions](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/discussions)
