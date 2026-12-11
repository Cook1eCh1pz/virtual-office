"""
Error handling and retry logic for data collection.

Implements graceful degradation, error state management, and retry mechanisms
for failed panels.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Any, Dict, List, Optional


class ErrorSeverity(Enum):
    """Enumeration of error severity levels."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class ErrorState(Enum):
    """Enumeration of panel error states."""

    HEALTHY = "healthy"
    DEGRADED = "degraded"
    ERROR = "error"
    UNAVAILABLE = "unavailable"


@dataclass
class PanelError:
    """An error that occurred in a panel."""

    panel_id: str
    timestamp: datetime
    message: str
    severity: ErrorSeverity
    error_type: str
    retry_count: int = 0
    last_retry: Optional[datetime] = None
    recoverable: bool = True

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"PanelError({self.panel_id}, {self.severity.value}, "
            f"retries={self.retry_count})"
        )


class ErrorTracker:
    """
    Tracks errors for individual panels with retry logic.

    Manages error state, retry attempts, and recovery strategies.
    """

    def __init__(self, max_retries: int = 3, retry_interval_seconds: int = 30):
        """
        Initialize error tracker.

        Args:
            max_retries: Maximum number of retry attempts.
            retry_interval_seconds: Seconds to wait between retries.
        """
        self.max_retries = max_retries
        self.retry_interval_seconds = retry_interval_seconds
        self._errors: Dict[str, PanelError] = {}
        self._error_history: Dict[str, List[PanelError]] = {}

    def record_error(
        self,
        panel_id: str,
        message: str,
        severity: ErrorSeverity = ErrorSeverity.ERROR,
        error_type: str = "unknown",
        recoverable: bool = True,
    ) -> PanelError:
        """
        Record an error for a panel.

        Args:
            panel_id: The ID of the panel that errored.
            message: Error message.
            severity: Error severity level.
            error_type: Type of error (e.g., 'permission_denied', 'timeout').
            recoverable: Whether the error is recoverable.

        Returns:
            The PanelError object that was recorded.
        """
        error = PanelError(
            panel_id=panel_id,
            timestamp=datetime.now(),
            message=message,
            severity=severity,
            error_type=error_type,
            recoverable=recoverable,
        )

        self._errors[panel_id] = error

        if panel_id not in self._error_history:
            self._error_history[panel_id] = []
        self._error_history[panel_id].append(error)

        return error

    def get_error(self, panel_id: str) -> Optional[PanelError]:
        """
        Get the current error for a panel.

        Args:
            panel_id: The ID of the panel.

        Returns:
            The current PanelError, or None if no error.
        """
        return self._errors.get(panel_id)

    def has_error(self, panel_id: str) -> bool:
        """
        Check if a panel has an active error.

        Args:
            panel_id: The ID of the panel.

        Returns:
            True if the panel has an active error.
        """
        return panel_id in self._errors

    def should_retry(self, panel_id: str) -> bool:
        """
        Check if a panel should be retried.

        Args:
            panel_id: The ID of the panel.

        Returns:
            True if the panel should be retried.
        """
        error = self._errors.get(panel_id)
        if not error:
            return False

        if not error.recoverable:
            return False

        if error.retry_count >= self.max_retries:
            return False

        if error.last_retry is None:
            return True

        elapsed = (datetime.now() - error.last_retry).total_seconds()
        return elapsed >= self.retry_interval_seconds

    def record_retry(self, panel_id: str) -> None:
        """
        Record a retry attempt for a panel.

        Args:
            panel_id: The ID of the panel.
        """
        error = self._errors.get(panel_id)
        if error:
            error.retry_count += 1
            error.last_retry = datetime.now()

    def clear_error(self, panel_id: str) -> None:
        """
        Clear the error for a panel.

        Args:
            panel_id: The ID of the panel.
        """
        if panel_id in self._errors:
            del self._errors[panel_id]

    def get_all_errors(self) -> Dict[str, PanelError]:
        """
        Get all current errors.

        Returns:
            Dictionary mapping panel IDs to PanelError objects.
        """
        return dict(self._errors)

    def get_error_history(self, panel_id: str) -> List[PanelError]:
        """
        Get the error history for a panel.

        Args:
            panel_id: The ID of the panel.

        Returns:
            List of PanelError objects for the panel.
        """
        return self._error_history.get(panel_id, [])

    def get_critical_errors(self) -> List[PanelError]:
        """
        Get all critical errors.

        Returns:
            List of critical PanelError objects.
        """
        return [
            error
            for error in self._errors.values()
            if error.severity == ErrorSeverity.CRITICAL
        ]

    def clear_all(self) -> None:
        """Clear all errors."""
        self._errors.clear()

    def __repr__(self) -> str:
        """Get string representation."""
        return f"ErrorTracker(active_errors={len(self._errors)})"


class GracefulDegradation:
    """
    Manages graceful degradation of panels based on resource availability.

    Implements panel priority ordering and visibility management.
    """

    # Panel priority order (higher number = higher priority)
    PANEL_PRIORITIES = {
        "system": 5,
        "processes": 4,
        "network": 3,
        "git": 2,
        "alerts": 1,
    }

    def __init__(self):
        """Initialize graceful degradation manager."""
        self._hidden_panels: set = set()
        self._unavailable_resources: Dict[str, str] = {}

    def mark_resource_unavailable(self, resource: str, reason: str) -> None:
        """
        Mark a resource as unavailable.

        Args:
            resource: The resource that's unavailable (e.g., 'git_access', 'network').
            reason: Reason for unavailability.
        """
        self._unavailable_resources[resource] = reason

    def mark_resource_available(self, resource: str) -> None:
        """
        Mark a resource as available again.

        Args:
            resource: The resource that's now available.
        """
        if resource in self._unavailable_resources:
            del self._unavailable_resources[resource]

    def hide_panel(self, panel_id: str) -> None:
        """
        Hide a panel due to space constraints or errors.

        Args:
            panel_id: The ID of the panel to hide.
        """
        self._hidden_panels.add(panel_id)

    def show_panel(self, panel_id: str) -> None:
        """
        Show a previously hidden panel.

        Args:
            panel_id: The ID of the panel to show.
        """
        self._hidden_panels.discard(panel_id)

    def is_panel_visible(self, panel_id: str) -> bool:
        """
        Check if a panel should be visible.

        Args:
            panel_id: The ID of the panel.

        Returns:
            True if the panel should be visible.
        """
        return panel_id not in self._hidden_panels

    def get_visible_panels(self, all_panels: List[str]) -> List[str]:
        """
        Get the list of visible panels in priority order.

        Args:
            all_panels: List of all available panel IDs.

        Returns:
            List of visible panel IDs sorted by priority (highest first).
        """
        visible = [p for p in all_panels if self.is_panel_visible(p)]
        return sorted(
            visible,
            key=lambda p: self.PANEL_PRIORITIES.get(p, 0),
            reverse=True,
        )

    def get_unavailable_resources(self) -> Dict[str, str]:
        """
        Get all unavailable resources and their reasons.

        Returns:
            Dictionary mapping resource names to reasons.
        """
        return dict(self._unavailable_resources)

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"GracefulDegradation(hidden_panels={len(self._hidden_panels)}, "
            f"unavailable_resources={len(self._unavailable_resources)})"
        )
