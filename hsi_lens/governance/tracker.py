"""
Governance Tracker.

Tracks governance decisions, approvals, and oversight activities
for AI systems.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from pydantic import BaseModel, Field

from hsi_lens.core.models import AISystem, RiskLevel, GovernanceRecord


class GovernanceDecision(BaseModel):
    """Governance decision record."""
    decision_id: str = Field(..., description="Unique decision ID")
    system_name: str = Field(..., description="AI system name")
    decision_type: str = Field(..., description="Decision type")
    decision: str = Field(..., description="The decision made")
    approvers: List[str] = Field(..., description="List of approvers")
    rationale: str = Field(..., description="Decision rationale")
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = Field(default_factory=dict)


class GovernanceTracker:
    """
    Tracks governance decisions and oversight.

    Maintains records of all governance decisions, approvals,
    and oversight activities for AI systems.
    """

    def __init__(self):
        """Initialize Governance Tracker."""
        self.decisions: List[GovernanceDecision] = []
        self.pending_reviews: List[str] = []

    def record_decision(
        self,
        decision_id: str,
        system_name: str,
        decision_type: str,
        decision: str,
        approvers: List[str],
        rationale: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> GovernanceDecision:
        """
        Record a governance decision.

        Args:
            decision_id: Unique decision identifier
            system_name: AI system name
            decision_type: Type of decision
            decision: The decision made
            approvers: List of approvers
            rationale: Decision rationale
            metadata: Additional metadata

        Returns:
            Governance decision record
        """
        gov_decision = GovernanceDecision(
            decision_id=decision_id,
            system_name=system_name,
            decision_type=decision_type,
            decision=decision,
            approvers=approvers,
            rationale=rationale,
            timestamp=datetime.now(),
            metadata=metadata or {}
        )

        self.decisions.append(gov_decision)
        return gov_decision

    def get_decisions(
        self,
        system_name: Optional[str] = None,
        decision_type: Optional[str] = None
    ) -> List[GovernanceDecision]:
        """
        Get governance decisions with optional filters.

        Args:
            system_name: Filter by system name
            decision_type: Filter by decision type

        Returns:
            List of matching decisions
        """
        decisions = self.decisions

        if system_name:
            decisions = [d for d in decisions if d.system_name == system_name]

        if decision_type:
            decisions = [d for d in decisions if d.decision_type == decision_type]

        return decisions

    def add_pending_review(self, system_name: str) -> None:
        """
        Add system to pending review queue.

        Args:
            system_name: System name
        """
        if system_name not in self.pending_reviews:
            self.pending_reviews.append(system_name)

    def remove_pending_review(self, system_name: str) -> None:
        """
        Remove system from pending review queue.

        Args:
            system_name: System name
        """
        if system_name in self.pending_reviews:
            self.pending_reviews.remove(system_name)

    def get_pending_reviews(self) -> List[str]:
        """Get list of systems pending review."""
        return self.pending_reviews.copy()

    def get_approval_coverage(self, system_name: str) -> Dict[str, Any]:
        """
        Get approval coverage for a system.

        Args:
            system_name: System name

        Returns:
            Approval coverage summary
        """
        system_decisions = self.get_decisions(system_name=system_name)

        decision_types = set(d.decision_type for d in system_decisions)
        approvers = set()
        for d in system_decisions:
            approvers.update(d.approvers)

        return {
            "system_name": system_name,
            "total_decisions": len(system_decisions),
            "decision_types": list(decision_types),
            "unique_approvers": list(approvers),
            "latest_decision": max(
                (d.timestamp for d in system_decisions),
                default=None
            )
        }
