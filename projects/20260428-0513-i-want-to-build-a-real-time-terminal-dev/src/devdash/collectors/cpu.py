"""
CPU metrics collection and monitoring.

Implements CPU usage monitoring with psutil, per-core and overall CPU metrics,
and cross-platform CPU data collection.
"""

from typing import Any, Dict, List, Optional
import psutil

from devdash.core.collectors import DataCollector


class CPUMetricsCollector(DataCollector):
    """
    Collects CPU usage metrics.

    Monitors overall CPU usage, per-core usage, and provides cross-platform
    CPU data collection for Windows, Linux, and macOS.
    """

    def __init__(self, collector_id: str = "cpu_metrics"):
        """
        Initialize the CPU metrics collector.

        Args:
            collector_id: Unique identifier for the collector.
        """
        super().__init__(collector_id)
        self._cpu_count = psutil.cpu_count(logical=True)
        self._cpu_count_physical = psutil.cpu_count(logical=False)

    async def collect(self) -> Dict[str, Any]:
        """
        Collect CPU metrics.

        Returns:
            Dictionary containing CPU metrics.
        """
        try:
            # Get overall CPU usage
            overall_percent = psutil.cpu_percent(interval=0.1)

            # Get per-core usage
            per_core_percent = psutil.cpu_percent(interval=0.1, percpu=True)

            # Get CPU frequency info (may not be available on all platforms)
            cpu_freq = self._get_cpu_frequency()

            # Get load averages (Unix-like systems only)
            load_avg = self._get_load_average()

            # Get CPU times
            cpu_times = psutil.cpu_times()

            return {
                "overall_percent": overall_percent,
                "per_core_percent": per_core_percent,
                "cpu_count": self._cpu_count,
                "cpu_count_physical": self._cpu_count_physical,
                "frequency": cpu_freq,
                "load_average": load_avg,
                "cpu_times": {
                    "user": cpu_times.user,
                    "system": cpu_times.system,
                    "idle": cpu_times.idle,
                    "nice": getattr(cpu_times, "nice", 0),
                    "iowait": getattr(cpu_times, "iowait", 0),
                    "irq": getattr(cpu_times, "irq", 0),
                    "softirq": getattr(cpu_times, "softirq", 0),
                },
            }

        except Exception as e:
            raise RuntimeError(f"Failed to collect CPU metrics: {str(e)}")

    def _get_cpu_frequency(self) -> Optional[Dict[str, float]]:
        """
        Get CPU frequency information.

        Returns:
            Dictionary with current, min, and max frequency in MHz, or None.
        """
        try:
            freq = psutil.cpu_freq()
            if freq:
                return {
                    "current": freq.current,
                    "min": freq.min,
                    "max": freq.max,
                }
        except (AttributeError, OSError):
            # Not available on this platform
            pass

        return None

    def _get_load_average(self) -> Optional[tuple]:
        """
        Get system load average.

        Returns:
            Tuple of (1min, 5min, 15min) load averages, or None.
        """
        try:
            return psutil.getloadavg()
        except (AttributeError, OSError):
            # Not available on this platform
            pass

        return None

    def validate_data(self, data: Dict[str, Any]) -> tuple[bool, List[str]]:
        """
        Validate collected CPU data.

        Args:
            data: The data to validate.

        Returns:
            Tuple of (is_valid, list_of_errors).
        """
        errors = []

        # Check required fields
        if "overall_percent" not in data:
            errors.append("Missing 'overall_percent'")
        else:
            overall = data["overall_percent"]
            if not isinstance(overall, (int, float)):
                errors.append("'overall_percent' must be numeric")
            elif not (0 <= overall <= 100):
                errors.append(f"'overall_percent' must be 0-100, got {overall}")

        if "per_core_percent" not in data:
            errors.append("Missing 'per_core_percent'")
        else:
            per_core = data["per_core_percent"]
            if not isinstance(per_core, (list, tuple)):
                errors.append("'per_core_percent' must be a list")
            else:
                for i, val in enumerate(per_core):
                    if not isinstance(val, (int, float)):
                        errors.append(f"'per_core_percent[{i}]' must be numeric")
                    elif not (0 <= val <= 100):
                        errors.append(
                            f"'per_core_percent[{i}]' must be 0-100, got {val}"
                        )

        if "cpu_count" not in data:
            errors.append("Missing 'cpu_count'")
        else:
            count = data["cpu_count"]
            if not isinstance(count, int) or count <= 0:
                errors.append("'cpu_count' must be positive integer")

        return len(errors) == 0, errors

    def get_overall_usage(self) -> Optional[float]:
        """
        Get the overall CPU usage percentage.

        Returns:
            CPU usage as percentage (0-100), or None if not available.
        """
        if self._last_result and self._last_result.success:
            return self._last_result.data.get("overall_percent")
        return None

    def get_per_core_usage(self) -> Optional[List[float]]:
        """
        Get per-core CPU usage percentages.

        Returns:
            List of per-core usage percentages, or None if not available.
        """
        if self._last_result and self._last_result.success:
            return self._last_result.data.get("per_core_percent")
        return None

    def get_cpu_count(self) -> int:
        """
        Get the number of logical CPUs.

        Returns:
            Number of logical CPUs.
        """
        return self._cpu_count

    def get_cpu_count_physical(self) -> int:
        """
        Get the number of physical CPUs.

        Returns:
            Number of physical CPUs.
        """
        return self._cpu_count_physical

    def get_load_average(self) -> Optional[tuple]:
        """
        Get system load average.

        Returns:
            Tuple of (1min, 5min, 15min) load averages, or None.
        """
        if self._last_result and self._last_result.success:
            return self._last_result.data.get("load_average")
        return None

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"CPUMetricsCollector({self.collector_id}, "
            f"cpus={self._cpu_count})"
        )


class CPUMetricsFormatter:
    """
    Formats CPU metrics for display.

    Provides utilities for formatting CPU data for the dashboard UI.
    """

    @staticmethod
    def format_percentage(percent: float) -> str:
        """
        Format a percentage value.

        Args:
            percent: Value between 0 and 100.

        Returns:
            Formatted string.
        """
        return f"{percent:.1f}%"

    @staticmethod
    def format_overall_usage(percent: float) -> str:
        """
        Format overall CPU usage.

        Args:
            percent: Overall CPU usage percentage.

        Returns:
            Formatted string with emoji indicator.
        """
        if percent < 30:
            emoji = "🟢"
        elif percent < 70:
            emoji = "🟡"
        else:
            emoji = "🔴"

        return f"{emoji} {percent:.1f}%"

    @staticmethod
    def format_core_usage(per_core: List[float]) -> str:
        """
        Format per-core CPU usage.

        Args:
            per_core: List of per-core usage percentages.

        Returns:
            Formatted string with all cores.
        """
        formatted_cores = [f"{p:.0f}%" for p in per_core]
        return " ".join(formatted_cores)

    @staticmethod
    def format_load_average(load_avg: Optional[tuple]) -> str:
        """
        Format load average.

        Args:
            load_avg: Tuple of (1min, 5min, 15min) load averages.

        Returns:
            Formatted string.
        """
        if not load_avg:
            return "N/A"

        return f"{load_avg[0]:.2f} {load_avg[1]:.2f} {load_avg[2]:.2f}"

    @staticmethod
    def get_usage_indicator(percent: float) -> str:
        """
        Get a text indicator for CPU usage level.

        Args:
            percent: Usage percentage.

        Returns:
            Indicator string.
        """
        if percent < 20:
            return "Idle"
        elif percent < 40:
            return "Low"
        elif percent < 60:
            return "Moderate"
        elif percent < 80:
            return "High"
        else:
            return "Critical"

    def __repr__(self) -> str:
        """Get string representation."""
        return "CPUMetricsFormatter()"
