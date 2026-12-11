"""
Data collection pipeline with base classes and validation.

Provides base classes for data collectors, data validation, and metrics
aggregation system.
"""

import asyncio
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple


@dataclass
class CollectorResult:
    """Result of a data collection operation."""

    collector_id: str
    timestamp: datetime
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    validation_errors: List[str] = field(default_factory=list)

    def __repr__(self) -> str:
        """Get string representation."""
        status = "OK" if self.success else "FAILED"
        return f"CollectorResult({self.collector_id}, {status})"


class DataValidator:
    """
    Validates and sanitizes collected data.

    Ensures data types are correct and values are within acceptable ranges.
    """

    @staticmethod
    def validate_numeric(
        value: Any,
        min_value: Optional[float] = None,
        max_value: Optional[float] = None,
        allow_negative: bool = True,
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate a numeric value.

        Args:
            value: The value to validate.
            min_value: Minimum acceptable value.
            max_value: Maximum acceptable value.
            allow_negative: Whether negative values are allowed.

        Returns:
            Tuple of (is_valid, error_message).
        """
        try:
            num = float(value)
        except (TypeError, ValueError):
            return False, f"Value {value} is not numeric"

        if not allow_negative and num < 0:
            return False, f"Value {num} must be non-negative"

        if min_value is not None and num < min_value:
            return False, f"Value {num} is below minimum {min_value}"

        if max_value is not None and num > max_value:
            return False, f"Value {num} exceeds maximum {max_value}"

        return True, None

    @staticmethod
    def validate_string(
        value: Any,
        min_length: int = 0,
        max_length: Optional[int] = None,
        allowed_chars: Optional[str] = None,
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate a string value.

        Args:
            value: The value to validate.
            min_length: Minimum string length.
            max_length: Maximum string length.
            allowed_chars: If provided, only these characters are allowed.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not isinstance(value, str):
            return False, f"Value {value} is not a string"

        if len(value) < min_length:
            return False, f"String length {len(value)} below minimum {min_length}"

        if max_length is not None and len(value) > max_length:
            return False, f"String length {len(value)} exceeds maximum {max_length}"

        if allowed_chars is not None:
            invalid_chars = set(value) - set(allowed_chars)
            if invalid_chars:
                return False, f"Invalid characters: {invalid_chars}"

        return True, None

    @staticmethod
    def validate_dict_keys(
        data: Any,
        required_keys: List[str],
        optional_keys: Optional[List[str]] = None,
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate a dictionary has required keys.

        Args:
            data: The dictionary to validate.
            required_keys: List of required keys.
            optional_keys: List of optional keys.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not isinstance(data, dict):
            return False, f"Data {data} is not a dictionary"

        missing_keys = set(required_keys) - set(data.keys())
        if missing_keys:
            return False, f"Missing required keys: {missing_keys}"

        if optional_keys:
            allowed_keys = set(required_keys) | set(optional_keys)
            extra_keys = set(data.keys()) - allowed_keys
            if extra_keys:
                return False, f"Unexpected keys: {extra_keys}"

        return True, None


class DataCollector(ABC):
    """
    Abstract base class for data collectors.

    Subclasses should implement the collect() method.
    """

    def __init__(self, collector_id: str):
        """
        Initialize a data collector.

        Args:
            collector_id: Unique identifier for the collector.
        """
        self.collector_id = collector_id
        self._last_result: Optional[CollectorResult] = None
        self._error_count = 0

    @abstractmethod
    async def collect(self) -> Dict[str, Any]:
        """
        Collect data.

        Subclasses must implement this method.

        Returns:
            Dictionary containing collected data.

        Raises:
            Exception: Any exception raised will be caught and recorded.
        """
        pass

    async def run(self) -> CollectorResult:
        """
        Run the collector and validate the result.

        Returns:
            CollectorResult containing the collected data or error information.
        """
        start_time = datetime.now()

        try:
            data = await self.collect()

            # Validate the data
            is_valid, errors = self.validate_data(data)

            result = CollectorResult(
                collector_id=self.collector_id,
                timestamp=start_time,
                success=is_valid,
                data=data if is_valid else None,
                validation_errors=errors if errors else [],
            )

            if is_valid:
                self._error_count = 0
            else:
                self._error_count += 1

            self._last_result = result
            return result

        except Exception as e:
            self._error_count += 1
            error_msg = str(e)

            result = CollectorResult(
                collector_id=self.collector_id,
                timestamp=start_time,
                success=False,
                error=error_msg,
            )
            self._last_result = result
            return result

    def validate_data(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Validate collected data.

        Override this method in subclasses to provide custom validation.

        Args:
            data: The data to validate.

        Returns:
            Tuple of (is_valid, list_of_errors).
        """
        return True, []

    def get_last_result(self) -> Optional[CollectorResult]:
        """Get the last collection result."""
        return self._last_result

    def get_error_count(self) -> int:
        """Get the number of consecutive errors."""
        return self._error_count

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"DataCollector({self.collector_id}, "
            f"errors={self._error_count})"
        )


class MetricsAggregator:
    """
    Aggregates metrics from multiple collectors.

    Combines and normalizes data from different sources.
    """

    def __init__(self):
        """Initialize the metrics aggregator."""
        self._collectors: Dict[str, DataCollector] = {}
        self._last_aggregation: Optional[Dict[str, Any]] = None

    def register_collector(self, collector: DataCollector) -> None:
        """
        Register a collector with the aggregator.

        Args:
            collector: The DataCollector to register.
        """
        self._collectors[collector.collector_id] = collector

    def unregister_collector(self, collector_id: str) -> None:
        """
        Unregister a collector.

        Args:
            collector_id: The ID of the collector to unregister.
        """
        if collector_id in self._collectors:
            del self._collectors[collector_id]

    async def aggregate(self) -> Dict[str, Any]:
        """
        Run all collectors and aggregate their results.

        Returns:
            Dictionary with aggregated metrics from all collectors.
        """
        aggregated = {
            "timestamp": datetime.now().isoformat(),
            "collectors": {},
        }

        # Run all collectors concurrently
        tasks = [collector.run() for collector in self._collectors.values()]
        results = await asyncio.gather(*tasks)

        # Process results
        for result in results:
            collector_data = {
                "success": result.success,
                "timestamp": result.timestamp.isoformat(),
            }

            if result.success:
                collector_data["data"] = result.data
            else:
                collector_data["error"] = result.error
                if result.validation_errors:
                    collector_data["validation_errors"] = result.validation_errors

            aggregated["collectors"][result.collector_id] = collector_data

        self._last_aggregation = aggregated
        return aggregated

    def get_collector_data(self, collector_id: str) -> Optional[Dict[str, Any]]:
        """
        Get data from a specific collector.

        Args:
            collector_id: The ID of the collector.

        Returns:
            The collector's data, or None if not available.
        """
        if not self._last_aggregation:
            return None

        collector_info = self._last_aggregation["collectors"].get(collector_id)
        if collector_info and collector_info.get("success"):
            return collector_info.get("data")

        return None

    def get_last_aggregation(self) -> Optional[Dict[str, Any]]:
        """Get the last aggregation result."""
        return self._last_aggregation

    def get_collector_status(self, collector_id: str) -> Optional[str]:
        """
        Get the status of a collector.

        Args:
            collector_id: The ID of the collector.

        Returns:
            Status string: 'healthy', 'error', or None if not found.
        """
        if not self._last_aggregation:
            return None

        collector_info = self._last_aggregation["collectors"].get(collector_id)
        if not collector_info:
            return None

        return "healthy" if collector_info.get("success") else "error"

    def __repr__(self) -> str:
        """Get string representation."""
        return f"MetricsAggregator(collectors={len(self._collectors)})"
