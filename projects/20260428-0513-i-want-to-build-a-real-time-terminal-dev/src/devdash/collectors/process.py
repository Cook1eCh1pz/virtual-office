"""Process metrics collector for top processes monitoring."""

from typing import Any, Dict

from src.devdash.core.collectors import DataCollector


class ProcessMetricsCollector(DataCollector):
    """
    Collects process metrics including top processes by CPU and RAM usage.

    Uses psutil for cross-platform process monitoring.
    """

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize process metrics collector.

        Args:
            config: Configuration dictionary with process settings.
        """
        super().__init__("process_metrics")
        self.config = config or {}

    async def collect(self) -> Dict[str, Any]:
        """
        Collect process metrics.

        Returns:
            Dictionary containing top processes data.
        """
        # Implementation will be added in Task T6.1.1-T6.1.2
        return {}

    def validate_data(self, data: Dict[str, Any]) -> tuple[bool, list[str]]:
        """
        Validate process metrics data.

        Args:
            data: The data to validate.

        Returns:
            Tuple of (is_valid, list_of_errors).
        """
        # Implementation will be added in Task T6.1.1-T6.1.2
        return True, []
