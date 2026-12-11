"""Network I/O metrics collector."""

from typing import Any, Dict

from src.devdash.core.collectors import DataCollector


class NetworkMetricsCollector(DataCollector):
    """
    Collects network I/O metrics per interface.

    Monitors bytes in/out and calculates rates for network interfaces.
    """

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize network metrics collector.

        Args:
            config: Configuration dictionary with network settings.
        """
        super().__init__("network_metrics")
        self.config = config or {}

    async def collect(self) -> Dict[str, Any]:
        """
        Collect network metrics.

        Returns:
            Dictionary containing network I/O data per interface.
        """
        # Implementation will be added in Task T7.1.1
        return {}

    def validate_data(self, data: Dict[str, Any]) -> tuple[bool, list[str]]:
        """
        Validate network metrics data.

        Args:
            data: The data to validate.

        Returns:
            Tuple of (is_valid, list_of_errors).
        """
        # Implementation will be added in Task T7.1.1
        return True, []
