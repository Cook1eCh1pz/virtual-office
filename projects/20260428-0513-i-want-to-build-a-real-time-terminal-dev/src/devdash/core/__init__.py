"""
Core infrastructure module for DevDash.

Provides platform detection, data structures, async task management,
error handling, and data collection framework.
"""

from devdash.core.application import DevDashApp
from devdash.core.async_tasks import AsyncTaskManager, Task, TaskResult, TaskState
from devdash.core.collectors import (
    CollectorResult,
    DataCollector,
    DataValidator,
    MetricsAggregator,
)
from devdash.core.data_structures import (
    Alert,
    AlertStorage,
    BoundedDeque,
    MetricDataPoint,
    MetricsStorage,
)
from devdash.core.error_handling import (
    ErrorSeverity,
    ErrorState,
    ErrorTracker,
    GracefulDegradation,
    PanelError,
)
from devdash.core.platform import PlatformDetector, PlatformType, get_platform_detector

__all__ = [
    "DevDashApp",
    "AsyncTaskManager",
    "Task",
    "TaskResult",
    "TaskState",
    "CollectorResult",
    "DataCollector",
    "DataValidator",
    "MetricsAggregator",
    "Alert",
    "AlertStorage",
    "BoundedDeque",
    "MetricDataPoint",
    "MetricsStorage",
    "ErrorSeverity",
    "ErrorState",
    "ErrorTracker",
    "GracefulDegradation",
    "PanelError",
    "PlatformDetector",
    "PlatformType",
    "get_platform_detector",
]
