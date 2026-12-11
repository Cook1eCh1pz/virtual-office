"""
Sparkline graphs and data visualization.

Implements 60-second sparkline graphs, data point visualization,
and graph scaling for metrics display.
"""

from typing import List, Optional, Tuple
from dataclasses import dataclass
from rich.text import Text
from rich.console import Console


@dataclass
class SparklineConfig:
    """Configuration for a sparkline graph."""

    max_points: int = 60  # 60 seconds of data
    min_value: float = 0.0
    max_value: float = 100.0
    width: int = 20  # Width in characters
    height: int = 3  # Height in lines

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"SparklineConfig(points={self.max_points}, "
            f"range={self.min_value}-{self.max_value}, "
            f"size={self.width}x{self.height})"
        )


class Sparkline:
    """
    Generates ASCII sparkline graphs from data points.

    Creates 60-second sparkline visualizations with automatic scaling.
    """

    # Unicode characters for sparkline
    SPARK_CHARS = "▁▂▃▄▅▆▇█"

    def __init__(self, config: SparklineConfig):
        """
        Initialize a sparkline.

        Args:
            config: SparklineConfig with graph settings.
        """
        self.config = config
        self.data_points: List[float] = []

    def add_point(self, value: float) -> None:
        """
        Add a data point to the sparkline.

        Args:
            value: The data point value.
        """
        # Clamp value to valid range
        clamped = max(self.config.min_value, min(self.config.max_value, value))
        self.data_points.append(clamped)

        # Keep only the most recent points
        if len(self.data_points) > self.config.max_points:
            self.data_points = self.data_points[-self.config.max_points:]

    def add_points(self, values: List[float]) -> None:
        """
        Add multiple data points.

        Args:
            values: List of data point values.
        """
        for value in values:
            self.add_point(value)

    def clear(self) -> None:
        """Clear all data points."""
        self.data_points.clear()

    def render(self) -> str:
        """
        Render the sparkline as a string.

        Returns:
            Sparkline graph as a string.
        """
        if not self.data_points:
            return "No data"

        # Use only the most recent points that fit the width
        points_to_render = self.data_points[-self.config.width:]

        # Normalize values to 0-7 (8 levels for SPARK_CHARS)
        min_val = min(points_to_render)
        max_val = max(points_to_render)

        if min_val == max_val:
            # All values are the same
            normalized = [4] * len(points_to_render)  # Middle value
        else:
            range_val = max_val - min_val
            normalized = [
                int((val - min_val) / range_val * 7)
                for val in points_to_render
            ]

        # Convert to sparkline characters
        spark_str = "".join(self.SPARK_CHARS[i] for i in normalized)

        # Pad to width if needed
        if len(spark_str) < self.config.width:
            spark_str = " " * (self.config.width - len(spark_str)) + spark_str

        return spark_str

    def render_with_scale(self) -> str:
        """
        Render the sparkline with value scale.

        Returns:
            Sparkline with min/max values displayed.
        """
        sparkline = self.render()

        if not self.data_points:
            return sparkline

        min_val = min(self.data_points)
        max_val = max(self.data_points)
        current_val = self.data_points[-1]

        return (
            f"[{min_val:.1f} {sparkline} {max_val:.1f}] "
            f"(current: {current_val:.1f})"
        )

    def get_data_points(self) -> List[float]:
        """
        Get all data points.

        Returns:
            List of data point values.
        """
        return self.data_points.copy()

    def get_statistics(self) -> Optional[dict]:
        """
        Get statistics about the data.

        Returns:
            Dictionary with min, max, avg, and current values.
        """
        if not self.data_points:
            return None

        values = self.data_points
        return {
            "min": min(values),
            "max": max(values),
            "avg": sum(values) / len(values),
            "current": values[-1],
            "count": len(values),
        }

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"Sparkline(points={len(self.data_points)}, "
            f"config={self.config})"
        )


class MultiSparkline:
    """
    Multiple sparklines for comparing metrics.

    Manages multiple sparklines with synchronized scaling.
    """

    def __init__(self, config: SparklineConfig):
        """
        Initialize multi-sparkline.

        Args:
            config: SparklineConfig for all sparklines.
        """
        self.config = config
        self.sparklines: dict[str, Sparkline] = {}

    def add_sparkline(self, name: str) -> Sparkline:
        """
        Add a new sparkline.

        Args:
            name: Name of the sparkline.

        Returns:
            The created Sparkline object.
        """
        sparkline = Sparkline(self.config)
        self.sparklines[name] = sparkline
        return sparkline

    def add_point(self, name: str, value: float) -> None:
        """
        Add a point to a sparkline.

        Args:
            name: Name of the sparkline.
            value: Data point value.
        """
        if name not in self.sparklines:
            self.add_sparkline(name)
        self.sparklines[name].add_point(value)

    def render_all(self) -> str:
        """
        Render all sparklines.

        Returns:
            Multi-line string with all sparklines.
        """
        lines = []
        for name, sparkline in self.sparklines.items():
            line = f"{name:15} {sparkline.render()}"
            lines.append(line)
        return "\n".join(lines)

    def get_sparkline(self, name: str) -> Optional[Sparkline]:
        """
        Get a specific sparkline.

        Args:
            name: Name of the sparkline.

        Returns:
            Sparkline object or None if not found.
        """
        return self.sparklines.get(name)

    def clear_all(self) -> None:
        """Clear all sparklines."""
        for sparkline in self.sparklines.values():
            sparkline.clear()

    def __repr__(self) -> str:
        """Get string representation."""
        return f"MultiSparkline(sparklines={len(self.sparklines)})"


class GraphScaler:
    """
    Scales data for visualization.

    Handles automatic scaling, normalization, and range calculation
    for graph rendering.
    """

    @staticmethod
    def normalize(
        value: float,
        min_val: float,
        max_val: float,
        target_min: float = 0.0,
        target_max: float = 1.0,
    ) -> float:
        """
        Normalize a value to a target range.

        Args:
            value: Value to normalize.
            min_val: Minimum of original range.
            max_val: Maximum of original range.
            target_min: Minimum of target range.
            target_max: Maximum of target range.

        Returns:
            Normalized value.
        """
        if min_val == max_val:
            return (target_min + target_max) / 2

        range_val = max_val - min_val
        normalized = (value - min_val) / range_val
        return target_min + (normalized * (target_max - target_min))

    @staticmethod
    def auto_scale(values: List[float]) -> Tuple[float, float]:
        """
        Calculate automatic scaling range for values.

        Args:
            values: List of data values.

        Returns:
            Tuple of (min_scale, max_scale).
        """
        if not values:
            return 0.0, 100.0

        min_val = min(values)
        max_val = max(values)

        if min_val == max_val:
            # All values the same
            return max(0, min_val - 10), min_val + 10

        # Add 10% padding
        range_val = max_val - min_val
        padding = range_val * 0.1

        return max(0, min_val - padding), max_val + padding

    @staticmethod
    def quantize(value: float, levels: int = 8) -> int:
        """
        Quantize a normalized value to discrete levels.

        Args:
            value: Value between 0 and 1.
            levels: Number of quantization levels.

        Returns:
            Quantized level (0 to levels-1).
        """
        clamped = max(0.0, min(1.0, value))
        return int(clamped * (levels - 1))

    @staticmethod
    def format_value(value: float, unit: str = "") -> str:
        """
        Format a value with appropriate precision.

        Args:
            value: Value to format.
            unit: Unit string.

        Returns:
            Formatted value string.
        """
        if abs(value) < 1:
            return f"{value:.2f}{unit}"
        elif abs(value) < 100:
            return f"{value:.1f}{unit}"
        else:
            return f"{value:.0f}{unit}"

    @staticmethod
    def format_with_unit(value: float) -> str:
        """
        Format a value with appropriate unit (B, KB, MB, GB).

        Args:
            value: Value in bytes.

        Returns:
            Formatted string with unit.
        """
        units = ["B", "KB", "MB", "GB", "TB"]
        unit_index = 0

        while value >= 1024 and unit_index < len(units) - 1:
            value /= 1024
            unit_index += 1

        return f"{value:.1f} {units[unit_index]}"

    def __repr__(self) -> str:
        """Get string representation."""
        return "GraphScaler()"
