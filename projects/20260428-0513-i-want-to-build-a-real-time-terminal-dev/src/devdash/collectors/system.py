"""System metrics collector for CPU, RAM, and disk usage."""

from typing import Any, Dict

from src.devdash.core.collectors import DataCollector


class SystemMetricsCollector(DataCollector):
    """
    Collects system metrics including CPU, RAM, and disk usage.

    Uses psutil for cross-platform compatibility.
    """

    def __init__(self):
        """Initialize system metrics collector."""
        super().__init__("system_metrics")

    async def collect(self) -> Dict[str, Any]:
        """
        Collect system metrics.

        Returns:
            Dictionary containing CPU, RAM, and disk metrics.
        """
        # Implementation will be added in Task T4.1.1-T4.1.3
        return {}

    def validate_data(self, data: Dict[str, Any]) -> tuple[bool, list[str]]:
        """
        Validate system metrics data.

        Args:
            data: The data to validate.

        Returns:
            Tuple of (is_valid, list_of_errors).
        """
        # Implementation will be added in Task T4.1.1-T4.1.3
        return True, []
