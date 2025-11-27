"""
Audit Log.

Maintains comprehensive audit trail of all AI system activities,
decisions, and changes for accountability and compliance.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from pydantic import BaseModel, Field
import json


class AuditEntry(BaseModel):
    """Single audit log entry."""
    entry_id: str = Field(..., description="Unique entry ID")
    timestamp: datetime = Field(default_factory=datetime.now)
    system_name: str = Field(..., description="AI system name")
    event_type: str = Field(..., description="Event type")
    actor: str = Field(..., description="Person or system performing action")
    action: str = Field(..., description="Action description")
    details: Dict[str, Any] = Field(default_factory=dict, description="Additional details")
    severity: str = Field(default="info", description="Severity: info, warning, critical")


class AuditLog:
    """
    Maintains audit trail for AI systems.

    Provides comprehensive logging of all activities, decisions,
    and changes for accountability and compliance.
    """

    def __init__(self):
        """Initialize Audit Log."""
        self.entries: List[AuditEntry] = []

    def log(
        self,
        entry_id: str,
        system_name: str,
        event_type: str,
        actor: str,
        action: str,
        details: Optional[Dict[str, Any]] = None,
        severity: str = "info"
    ) -> AuditEntry:
        """
        Log an audit entry.

        Args:
            entry_id: Unique entry identifier
            system_name: AI system name
            event_type: Event type
            actor: Person or system performing action
            action: Action description
            details: Additional details
            severity: Severity level

        Returns:
            Audit entry
        """
        entry = AuditEntry(
            entry_id=entry_id,
            timestamp=datetime.now(),
            system_name=system_name,
            event_type=event_type,
            actor=actor,
            action=action,
            details=details or {},
            severity=severity
        )

        self.entries.append(entry)
        return entry

    def get_entries(
        self,
        system_name: Optional[str] = None,
        event_type: Optional[str] = None,
        actor: Optional[str] = None,
        severity: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[AuditEntry]:
        """
        Query audit entries with filters.

        Args:
            system_name: Filter by system name
            event_type: Filter by event type
            actor: Filter by actor
            severity: Filter by severity
            start_date: Filter by start date
            end_date: Filter by end date

        Returns:
            List of matching audit entries
        """
        entries = self.entries

        if system_name:
            entries = [e for e in entries if e.system_name == system_name]

        if event_type:
            entries = [e for e in entries if e.event_type == event_type]

        if actor:
            entries = [e for e in entries if e.actor == actor]

        if severity:
            entries = [e for e in entries if e.severity == severity]

        if start_date:
            entries = [e for e in entries if e.timestamp >= start_date]

        if end_date:
            entries = [e for e in entries if e.timestamp <= end_date]

        return entries

    def export_to_json(self, file_path: str) -> None:
        """
        Export audit log to JSON file.

        Args:
            file_path: Output file path
        """
        data = [entry.dict() for entry in self.entries]

        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2, default=str)

    def get_summary(self) -> Dict[str, Any]:
        """Get audit log summary."""
        return {
            "total_entries": len(self.entries),
            "systems": len(set(e.system_name for e in self.entries)),
            "event_types": list(set(e.event_type for e in self.entries)),
            "actors": list(set(e.actor for e in self.entries)),
            "severity_distribution": {
                "info": len([e for e in self.entries if e.severity == "info"]),
                "warning": len([e for e in self.entries if e.severity == "warning"]),
                "critical": len([e for e in self.entries if e.severity == "critical"]),
            },
            "date_range": {
                "earliest": min((e.timestamp for e in self.entries), default=None),
                "latest": max((e.timestamp for e in self.entries), default=None),
            }
        }
