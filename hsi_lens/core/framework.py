"""
Main HSI-Lens Framework class.

This module provides the primary interface for interacting with
the HSI-Lens Framework, including system registration, assessment,
and governance tracking.
"""

from typing import List, Dict, Optional, Any
from datetime import datetime

from hsi_lens.core.models import (
    AISystem,
    AssessmentResult,
    GovernanceRecord,
    IncidentReport,
    RiskLevel,
)


class HSIFramework:
    """
    Main HSI-Lens Framework orchestrator.

    This class provides the primary interface for:
    - Registering AI systems
    - Running HSI assessments
    - Tracking governance decisions
    - Managing incidents
    - Generating reports
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize HSI Framework.

        Args:
            config: Optional configuration dictionary
        """
        self.config = config or {}
        self.systems: Dict[str, AISystem] = {}
        self.assessments: List[AssessmentResult] = []
        self.governance_records: List[GovernanceRecord] = []
        self.incidents: List[IncidentReport] = []

    def register_system(self, system: AISystem) -> None:
        """
        Register an AI system for tracking and assessment.

        Args:
            system: AI system to register
        """
        self.systems[system.name] = system

    def get_system(self, name: str) -> Optional[AISystem]:
        """
        Get registered AI system by name.

        Args:
            name: System name

        Returns:
            AI system or None if not found
        """
        return self.systems.get(name)

    def list_systems(
        self,
        risk_level: Optional[RiskLevel] = None,
        deployment_stage: Optional[str] = None
    ) -> List[AISystem]:
        """
        List registered systems with optional filters.

        Args:
            risk_level: Filter by risk level
            deployment_stage: Filter by deployment stage

        Returns:
            List of matching AI systems
        """
        systems = list(self.systems.values())

        if risk_level:
            systems = [s for s in systems if s.risk_level == risk_level]

        if deployment_stage:
            systems = [s for s in systems if s.deployment_stage == deployment_stage]

        return systems

    def record_assessment(self, assessment: AssessmentResult) -> None:
        """
        Record an assessment result.

        Args:
            assessment: Assessment result to record
        """
        self.assessments.append(assessment)

    def get_latest_assessment(self, system_name: str) -> Optional[AssessmentResult]:
        """
        Get most recent assessment for a system.

        Args:
            system_name: System name

        Returns:
            Latest assessment or None
        """
        system_assessments = [
            a for a in self.assessments
            if a.system.name == system_name
        ]

        if not system_assessments:
            return None

        return max(system_assessments, key=lambda a: a.timestamp)

    def record_governance_decision(self, record: GovernanceRecord) -> None:
        """
        Record a governance decision.

        Args:
            record: Governance record
        """
        self.governance_records.append(record)

    def report_incident(self, incident: IncidentReport) -> None:
        """
        Report an AI incident.

        Args:
            incident: Incident report
        """
        self.incidents.append(incident)

    def get_incidents(
        self,
        system_name: Optional[str] = None,
        severity: Optional[RiskLevel] = None,
        status: Optional[str] = None
    ) -> List[IncidentReport]:
        """
        Get incidents with optional filters.

        Args:
            system_name: Filter by system name
            severity: Filter by severity
            status: Filter by resolution status

        Returns:
            List of matching incidents
        """
        incidents = self.incidents

        if system_name:
            incidents = [i for i in incidents if i.system_name == system_name]

        if severity:
            incidents = [i for i in incidents if i.severity == severity]

        if status:
            incidents = [i for i in incidents if i.resolution_status == status]

        return incidents

    def get_systems_requiring_review(self) -> List[AISystem]:
        """
        Get systems that require governance review.

        Returns:
            List of systems requiring review
        """
        requiring_review = []

        for system in self.systems.values():
            latest_assessment = self.get_latest_assessment(system.name)

            # Requires review if no assessment exists
            if latest_assessment is None:
                requiring_review.append(system)
                continue

            # Requires review if high/critical risk and not passing
            if system.risk_level in [RiskLevel.CRITICAL, RiskLevel.HIGH]:
                if not latest_assessment.passes():
                    requiring_review.append(system)
                    continue

            # Requires review if assessment is old (>90 days)
            days_since_assessment = (datetime.now() - latest_assessment.timestamp).days
            if days_since_assessment > 90:
                requiring_review.append(system)

        return requiring_review

    def generate_trust_report(self) -> Dict[str, Any]:
        """
        Generate Trust Center report.

        Returns:
            Trust report dictionary
        """
        total_systems = len(self.systems)
        assessed_systems = len(set(a.system.name for a in self.assessments))

        passing_assessments = [a for a in self.assessments if a.passes()]
        pass_rate = (
            len(passing_assessments) / len(self.assessments) * 100
            if self.assessments else 0
        )

        open_incidents = [i for i in self.incidents if i.resolution_status == "open"]
        critical_incidents = [
            i for i in self.incidents
            if i.severity == RiskLevel.CRITICAL and i.resolution_status != "closed"
        ]

        return {
            "report_date": datetime.now().isoformat(),
            "systems": {
                "total": total_systems,
                "assessed": assessed_systems,
                "by_risk_level": self._count_by_risk_level(),
                "by_stage": self._count_by_stage(),
            },
            "assessments": {
                "total": len(self.assessments),
                "pass_rate": round(pass_rate, 2),
                "requiring_review": len(self.get_systems_requiring_review()),
            },
            "incidents": {
                "total": len(self.incidents),
                "open": len(open_incidents),
                "critical_open": len(critical_incidents),
            },
            "governance": {
                "decisions_recorded": len(self.governance_records),
            }
        }

    def _count_by_risk_level(self) -> Dict[str, int]:
        """Count systems by risk level."""
        counts = {level.value: 0 for level in RiskLevel}
        for system in self.systems.values():
            counts[system.risk_level.value] += 1
        return counts

    def _count_by_stage(self) -> Dict[str, int]:
        """Count systems by deployment stage."""
        counts: Dict[str, int] = {}
        for system in self.systems.values():
            stage = system.deployment_stage
            counts[stage] = counts.get(stage, 0) + 1
        return counts
