"""
Governance Tracking Example.

Demonstrates how to use governance tracking and audit logging
for AI system oversight.
"""

from datetime import datetime
from hsi_lens import HSIFramework, AISystem, RiskLevel, SystemCategory
from hsi_lens.core.models import GovernanceRecord, IncidentReport
from hsi_lens.governance import GovernanceTracker, AuditLog

# Initialize governance system
tracker = GovernanceTracker()
audit_log = AuditLog()

# Create an AI system
system = AISystem(
    name="Blockchain Rewards Automation",
    description="Automated reward calculation and distribution system",
    category=SystemCategory.FINANCIAL_AUTOMATION,
    risk_level=RiskLevel.CRITICAL,
    stakeholders=["users", "treasury", "finance_team"],
    deployment_stage="development"
)

print(f"\n{'='*60}")
print("Governance Tracking Example")
print(f"{'='*60}\n")

# Record deployment decision
print("1. Recording deployment decision...")
decision = tracker.record_decision(
    decision_id="DEC-2025-001",
    system_name=system.name,
    decision_type="deployment_approval",
    decision="Approved for beta deployment with conditions",
    approvers=["Founder", "CTO", "AI Ethics Lead", "CFO"],
    rationale="System meets HSI requirements with 88/100 score. "
              "Requires enhanced monitoring for financial accuracy.",
    metadata={
        "assessment_score": 88,
        "conditions": [
            "Daily accuracy monitoring",
            "Weekly governance review",
            "Emergency kill-switch authority to CFO"
        ]
    }
)

audit_log.log(
    entry_id="LOG-2025-001",
    system_name=system.name,
    event_type="governance_decision",
    actor="AI Ethics Lead",
    action="Recorded deployment approval decision",
    details={"decision_id": decision.decision_id},
    severity="info"
)

print(f"   ✓ Decision recorded: {decision.decision_id}")
print(f"   ✓ Approvers: {', '.join(decision.approvers)}")

# Simulate incident reporting
print("\n2. Reporting incident...")

# Log incident in audit trail
audit_log.log(
    entry_id="LOG-2025-002",
    system_name=system.name,
    event_type="incident_detected",
    actor="Monitoring System",
    action="Detected reward calculation anomaly",
    details={
        "affected_users": 3,
        "discrepancy": "0.5% over-allocation"
    },
    severity="warning"
)

# Report to framework
framework = HSIFramework()
framework.register_system(system)

incident = IncidentReport(
    system_name=system.name,
    incident_type="financial",
    severity=RiskLevel.MEDIUM,
    description="Reward calculation resulted in 0.5% over-allocation for 3 users",
    impact="Minor treasury exposure, ~$15 over-allocated",
    reported_by="Automated Monitoring",
    resolution_status="investigating"
)

framework.report_incident(incident)

print(f"   ✓ Incident reported: {incident.incident_type}")
print(f"   ✓ Severity: {incident.severity.value}")
print(f"   ✓ Status: {incident.resolution_status}")

# Record remediation decision
print("\n3. Recording remediation decision...")

remediation_decision = tracker.record_decision(
    decision_id="DEC-2025-002",
    system_name=system.name,
    decision_type="incident_remediation",
    decision="Approve bug fix and user reimbursement",
    approvers=["CTO", "CFO"],
    rationale="Root cause identified as rounding error. "
              "Fix deployed and users reimbursed.",
    metadata={
        "incident_id": "INC-2025-001",
        "fix_deployed": True,
        "users_reimbursed": 3,
        "cost": "$15"
    }
)

audit_log.log(
    entry_id="LOG-2025-003",
    system_name=system.name,
    event_type="incident_resolved",
    actor="CTO",
    action="Approved remediation and deployed fix",
    details={"decision_id": remediation_decision.decision_id},
    severity="info"
)

print(f"   ✓ Remediation approved: {remediation_decision.decision_id}")

# Generate governance summary
print("\n4. Governance Summary:")
print(f"{'='*60}")

coverage = tracker.get_approval_coverage(system.name)
print(f"   System: {coverage['system_name']}")
print(f"   Total Decisions: {coverage['total_decisions']}")
print(f"   Decision Types: {', '.join(coverage['decision_types'])}")
print(f"   Approvers: {', '.join(coverage['unique_approvers'])}")

# Audit log summary
print("\n5. Audit Log Summary:")
print(f"{'='*60}")

audit_summary = audit_log.get_summary()
print(f"   Total Entries: {audit_summary['total_entries']}")
print(f"   Event Types: {', '.join(audit_summary['event_types'])}")
print(f"   Severity Distribution:")
for severity, count in audit_summary['severity_distribution'].items():
    print(f"     - {severity}: {count}")

# Export audit log
audit_log.export_to_json("audit_log_export.json")
print("\n   ✓ Audit log exported to: audit_log_export.json")

print(f"\n{'='*60}\n")
