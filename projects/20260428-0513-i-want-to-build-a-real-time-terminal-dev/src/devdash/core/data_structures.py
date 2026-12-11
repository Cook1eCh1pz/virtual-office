"""
Memory management and data structures for metrics storage.

This module provides bounded memory usage patterns and data retention policies
for metrics, alerts, and other time-series data.
"""

from collections import deque
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, Deque, Dict, List, Optional


@dataclass
class MetricDataPoint:
    """A single data point for a metric."""

    timestamp: datetime
    value: float

    def __repr__(self) -> str:
        """Get string representation of metric data point."""
        return f"MetricDataPoint(ts={self.timestamp.isoformat()}, value={self.value})"


@dataclass
class Alert:
    """An alert event with timestamp and metadata."""

    timestamp: datetime
    title: str
    message: str
    severity: str = "info"  # info, warning, error, critical
    source: str = "system"  # system, git, process, network, etc.
    is_active: bool = True

    def __repr__(self) -> str:
        """Get string representation of alert."""
        status = "ACTIVE" if self.is_active else "CLEARED"
        return (
            f"Alert({status}, {self.severity.upper()}, "
            f"{self.title} at {self.timestamp.isoformat()})"
        )


class BoundedDeque:
    """
    A deque with a maximum size that automatically removes oldest items.

    Used for storing time-series data with bounded memory usage.
    """

    def __init__(self, max_size: int):
        """
        Initialize a bounded deque.

        Args:
            max_size: Maximum number of items to store.
        """
        if max_size <= 0:
            raise ValueError("max_size must be positive")
        self.max_size = max_size
        self._deque: Deque[Any] = deque(maxlen=max_size)

    def append(self, item: Any) -> None:
        """
        Add an item to the deque.

        If the deque is at max capacity, the oldest item is automatically removed.

        Args:
            item: The item to add.
        """
        self._deque.append(item)

    def extend(self, items: List[Any]) -> None:
        """
        Add multiple items to the deque.

        Args:
            items: List of items to add.
        """
        self._deque.extend(items)

    def clear(self) -> None:
        """Clear all items from the deque."""
        self._deque.clear()

    def __len__(self) -> int:
        """Get the number of items in the deque."""
        return len(self._deque)

    def __iter__(self):
        """Iterate over items in the deque."""
        return iter(self._deque)

    def __getitem__(self, index: int) -> Any:
        """Get an item by index."""
        return self._deque[index]

    def __repr__(self) -> str:
        """Get string representation."""
        return f"BoundedDeque(size={len(self._deque)}, max_size={self.max_size})"


class MetricsStorage:
    """
    Storage for time-series metrics with bounded memory usage.

    Maintains separate bounded deques for different metrics, with a default
    retention of 60 seconds of data points.
    """

    def __init__(self, retention_seconds: int = 60, max_points: int = 60):
        """
        Initialize metrics storage.

        Args:
            retention_seconds: How long to retain data in seconds.
            max_points: Maximum number of data points per metric.
        """
        self.retention_seconds = retention_seconds
        self.max_points = max_points
        self._metrics: Dict[str, BoundedDeque] = {}
        self._last_cleanup = datetime.now()

    def add_metric(self, metric_name: str, value: float) -> None:
        """
        Add a metric data point.

        Args:
            metric_name: Name of the metric (e.g., 'cpu_usage', 'memory_usage').
            value: The metric value.
        """
        if metric_name not in self._metrics:
            self._metrics[metric_name] = BoundedDeque(self.max_points)

        data_point = MetricDataPoint(timestamp=datetime.now(), value=value)
        self._metrics[metric_name].append(data_point)

    def get_metric(self, metric_name: str) -> List[MetricDataPoint]:
        """
        Get all data points for a metric.

        Args:
            metric_name: Name of the metric.

        Returns:
            List of MetricDataPoint objects, or empty list if metric doesn't exist.
        """
        if metric_name not in self._metrics:
            return []
        return list(self._metrics[metric_name])

    def get_metric_values(self, metric_name: str) -> List[float]:
        """
        Get all values for a metric.

        Args:
            metric_name: Name of the metric.

        Returns:
            List of float values, or empty list if metric doesn't exist.
        """
        return [point.value for point in self.get_metric(metric_name)]

    def get_latest_value(self, metric_name: str) -> Optional[float]:
        """
        Get the most recent value for a metric.

        Args:
            metric_name: Name of the metric.

        Returns:
            The latest value, or None if metric doesn't exist or is empty.
        """
        metric_data = self.get_metric(metric_name)
        if metric_data:
            return metric_data[-1].value
        return None

    def cleanup_old_data(self) -> None:
        """
        Remove data points older than retention_seconds.

        This method is called periodically to maintain the retention policy.
        """
        cutoff_time = datetime.now() - timedelta(seconds=self.retention_seconds)

        for metric_name in list(self._metrics.keys()):
            deque_obj = self._metrics[metric_name]
            # Keep only recent points
            recent_points = [
                point for point in deque_obj if point.timestamp >= cutoff_time
            ]

            if recent_points:
                deque_obj.clear()
                deque_obj.extend(recent_points)
            else:
                del self._metrics[metric_name]

        self._last_cleanup = datetime.now()

    def get_all_metrics(self) -> Dict[str, List[MetricDataPoint]]:
        """
        Get all metrics and their data points.

        Returns:
            Dictionary mapping metric names to lists of data points.
        """
        return {name: list(deque_obj) for name, deque_obj in self._metrics.items()}

    def clear(self) -> None:
        """Clear all metrics."""
        self._metrics.clear()

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"MetricsStorage(metrics={len(self._metrics)}, "
            f"retention={self.retention_seconds}s)"
        )


class AlertStorage:
    """
    Storage for alerts with bounded memory usage.

    Maintains the last N alerts (default 50) with automatic cleanup of
    cleared alerts and old data.
    """

    def __init__(self, max_alerts: int = 50):
        """
        Initialize alert storage.

        Args:
            max_alerts: Maximum number of alerts to store.
        """
        self.max_alerts = max_alerts
        self._alerts: BoundedDeque = BoundedDeque(max_alerts)
        self._active_alerts: Dict[str, Alert] = {}

    def add_alert(self, alert: Alert) -> None:
        """
        Add an alert.

        Args:
            alert: The Alert object to add.
        """
        self._alerts.append(alert)
        if alert.is_active:
            # Use title+source as key to track active alerts
            key = f"{alert.source}:{alert.title}"
            self._active_alerts[key] = alert

    def create_and_add_alert(
        self,
        title: str,
        message: str,
        severity: str = "info",
        source: str = "system",
    ) -> Alert:
        """
        Create and add an alert in one operation.

        Args:
            title: Alert title.
            message: Alert message.
            severity: Alert severity (info, warning, error, critical).
            source: Alert source (system, git, process, network, etc.).

        Returns:
            The created Alert object.
        """
        alert = Alert(
            timestamp=datetime.now(),
            title=title,
            message=message,
            severity=severity,
            source=source,
            is_active=True,
        )
        self.add_alert(alert)
        return alert

    def clear_alert(self, source: str, title: str) -> None:
        """
        Clear an active alert by marking it as inactive.

        Args:
            source: Alert source.
            title: Alert title.
        """
        key = f"{source}:{title}"
        if key in self._active_alerts:
            alert = self._active_alerts[key]
            alert.is_active = False
            del self._active_alerts[key]

    def get_all_alerts(self) -> List[Alert]:
        """
        Get all alerts (active and cleared).

        Returns:
            List of all Alert objects.
        """
        return list(self._alerts)

    def get_active_alerts(self) -> List[Alert]:
        """
        Get only active alerts.

        Returns:
            List of active Alert objects.
        """
        return list(self._active_alerts.values())

    def get_alert_count(self) -> int:
        """Get the total number of alerts stored."""
        return len(self._alerts)

    def get_active_alert_count(self) -> int:
        """Get the number of active alerts."""
        return len(self._active_alerts)

    def clear_all(self) -> None:
        """Clear all alerts."""
        self._alerts.clear()
        self._active_alerts.clear()

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"AlertStorage(total={len(self._alerts)}, "
            f"active={len(self._active_alerts)}, max={self.max_alerts})"
        )
