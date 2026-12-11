"""
Color scheme and theming system.

Implements configurable color thresholds, consistent color palette,
and Rich styling for the dashboard.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional, Tuple
from rich.style import Style
from rich.console import Console


class ColorLevel(Enum):
    """Color levels based on metric thresholds."""

    GREEN = "green"
    YELLOW = "yellow"
    RED = "red"


@dataclass
class ColorThresholds:
    """
    Color threshold configuration.

    Defines the percentage thresholds for color transitions.
    """

    green_max: float = 60.0  # Usage below this is green
    yellow_max: float = 80.0  # Usage between green and yellow
    red_max: float = 100.0  # Usage above yellow is red

    def get_color_level(self, percentage: float) -> ColorLevel:
        """
        Get the color level for a percentage value.

        Args:
            percentage: Value between 0 and 100.

        Returns:
            ColorLevel based on the percentage.
        """
        if percentage < self.green_max:
            return ColorLevel.GREEN
        elif percentage < self.yellow_max:
            return ColorLevel.YELLOW
        else:
            return ColorLevel.RED

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"ColorThresholds(green<{self.green_max}, "
            f"yellow<{self.yellow_max}, red<{self.red_max})"
        )


class ColorScheme:
    """
    Consistent color palette for the dashboard.

    Provides Rich styles for different UI elements and metric levels.
    """

    # Standard colors
    COLORS = {
        "green": "#00ff00",
        "yellow": "#ffff00",
        "red": "#ff0000",
        "blue": "#0088ff",
        "cyan": "#00ffff",
        "magenta": "#ff00ff",
        "white": "#ffffff",
        "gray": "#808080",
        "dark_gray": "#404040",
    }

    # Default theme styles
    DEFAULT_STYLES = {
        # Panel styles
        "panel_title": Style(bold=True, color="bright_blue"),
        "panel_title_focused": Style(bold=True, color="bright_blue", reverse=True),
        "panel_border_active": Style(color="bright_blue"),
        "panel_border_inactive": Style(color="gray"),
        "panel_border_error": Style(color="red"),
        "panel_border_paused": Style(color="yellow"),

        # Metric styles
        "metric_label": Style(color="white"),
        "metric_value_green": Style(color="green", bold=True),
        "metric_value_yellow": Style(color="yellow", bold=True),
        "metric_value_red": Style(color="red", bold=True),

        # Text styles
        "text_normal": Style(color="white"),
        "text_dim": Style(color="gray", dim=True),
        "text_error": Style(color="red", bold=True),
        "text_warning": Style(color="yellow", bold=True),
        "text_success": Style(color="green", bold=True),

        # Indicator styles
        "indicator_active": Style(color="green"),
        "indicator_inactive": Style(color="gray"),
        "indicator_error": Style(color="red"),

        # Header/Footer styles
        "header": Style(bold=True, color="white", bgcolor="blue"),
        "footer": Style(color="white", bgcolor="blue"),
    }

    # Dark theme (reduced brightness)
    DARK_STYLES = {
        "panel_title": Style(bold=True, color="blue"),
        "panel_title_focused": Style(bold=True, color="cyan", reverse=True),
        "panel_border_active": Style(color="blue"),
        "panel_border_inactive": Style(color="dark_gray"),
        "panel_border_error": Style(color="red"),
        "panel_border_paused": Style(color="yellow"),

        "metric_label": Style(color="gray"),
        "metric_value_green": Style(color="green"),
        "metric_value_yellow": Style(color="yellow"),
        "metric_value_red": Style(color="red"),

        "text_normal": Style(color="gray"),
        "text_dim": Style(color="dark_gray", dim=True),
        "text_error": Style(color="red"),
        "text_warning": Style(color="yellow"),
        "text_success": Style(color="green"),

        "indicator_active": Style(color="green"),
        "indicator_inactive": Style(color="dark_gray"),
        "indicator_error": Style(color="red"),

        "header": Style(bold=True, color="gray", bgcolor="dark_gray"),
        "footer": Style(color="gray", bgcolor="dark_gray"),
    }

    def __init__(self, theme: str = "default", thresholds: Optional[ColorThresholds] = None):
        """
        Initialize the color scheme.

        Args:
            theme: Theme name ("default" or "dark").
            thresholds: Optional custom color thresholds.
        """
        self.theme = theme
        self.thresholds = thresholds or ColorThresholds()
        self.styles = self._get_theme_styles(theme)

    def _get_theme_styles(self, theme: str) -> Dict[str, Style]:
        """
        Get styles for the specified theme.

        Args:
            theme: Theme name.

        Returns:
            Dictionary of style name to Style object.
        """
        if theme == "dark":
            return self.DARK_STYLES.copy()
        else:  # default
            return self.DEFAULT_STYLES.copy()

    def get_metric_style(self, percentage: float) -> Style:
        """
        Get the style for a metric value based on percentage.

        Args:
            percentage: Value between 0 and 100.

        Returns:
            Rich Style object.
        """
        color_level = self.thresholds.get_color_level(percentage)

        if color_level == ColorLevel.GREEN:
            return self.styles.get("metric_value_green", Style())
        elif color_level == ColorLevel.YELLOW:
            return self.styles.get("metric_value_yellow", Style())
        else:  # RED
            return self.styles.get("metric_value_red", Style())

    def get_style(self, style_name: str) -> Style:
        """
        Get a style by name.

        Args:
            style_name: Name of the style.

        Returns:
            Rich Style object, or empty style if not found.
        """
        return self.styles.get(style_name, Style())

    def get_panel_border_style(self, is_focused: bool, is_error: bool, is_paused: bool) -> str:
        """
        Get the panel border style based on state.

        Args:
            is_focused: Whether panel is focused.
            is_error: Whether panel is in error state.
            is_paused: Whether panel is paused.

        Returns:
            Style name string.
        """
        if is_error:
            return "panel_border_error"
        elif is_paused:
            return "panel_border_paused"
        elif is_focused:
            return "panel_border_active"
        else:
            return "panel_border_inactive"

    def format_metric(
        self,
        label: str,
        value: float,
        unit: str = "%",
        percentage: Optional[float] = None,
    ) -> str:
        """
        Format a metric with appropriate styling.

        Args:
            label: Metric label.
            value: Metric value.
            unit: Unit string (default "%").
            percentage: Optional percentage for color determination.

        Returns:
            Formatted string with Rich markup.
        """
        if percentage is None:
            percentage = value

        color_level = self.thresholds.get_color_level(percentage)

        if color_level == ColorLevel.GREEN:
            color = "green"
        elif color_level == ColorLevel.YELLOW:
            color = "yellow"
        else:
            color = "red"

        return f"[white]{label}:[/white] [{color}]{value:.1f}{unit}[/{color}]"

    def format_title_with_metrics(self, title: str, metrics: Dict[str, str]) -> str:
        """
        Format a panel title with metrics in brackets.

        Args:
            title: Panel title.
            metrics: Dictionary of metric name to value string.

        Returns:
            Formatted title string.
        """
        if not metrics:
            return title

        metric_str = " | ".join(
            f"{name}: {value}" for name, value in metrics.items()
        )
        return f"{title} [{metric_str}]"

    def create_status_indicator(self, is_active: bool) -> str:
        """
        Create a status indicator symbol.

        Args:
            is_active: Whether the status is active.

        Returns:
            Formatted status indicator string.
        """
        if is_active:
            return "[green]●[/green]"
        else:
            return "[gray]○[/gray]"

    def __repr__(self) -> str:
        """Get string representation."""
        return f"ColorScheme(theme={self.theme}, thresholds={self.thresholds})"


class ThemeManager:
    """
    Manages theme configuration and switching.

    Provides centralized theme management for the entire dashboard.
    """

    AVAILABLE_THEMES = ["default", "dark"]

    def __init__(self, theme: str = "default", thresholds: Optional[ColorThresholds] = None):
        """
        Initialize the theme manager.

        Args:
            theme: Initial theme name.
            thresholds: Optional custom color thresholds.
        """
        if theme not in self.AVAILABLE_THEMES:
            theme = "default"

        self.current_theme = theme
        self.color_scheme = ColorScheme(theme, thresholds)
        self.thresholds = thresholds or ColorThresholds()

    def set_theme(self, theme: str) -> bool:
        """
        Set the current theme.

        Args:
            theme: Theme name.

        Returns:
            True if theme was changed, False if invalid.
        """
        if theme not in self.AVAILABLE_THEMES:
            return False

        self.current_theme = theme
        self.color_scheme = ColorScheme(theme, self.thresholds)
        return True

    def set_thresholds(self, thresholds: ColorThresholds) -> None:
        """
        Set custom color thresholds.

        Args:
            thresholds: New color thresholds.
        """
        self.thresholds = thresholds
        self.color_scheme = ColorScheme(self.current_theme, thresholds)

    def get_color_scheme(self) -> ColorScheme:
        """
        Get the current color scheme.

        Returns:
            Current ColorScheme object.
        """
        return self.color_scheme

    def get_style(self, style_name: str) -> Style:
        """
        Get a style from the current color scheme.

        Args:
            style_name: Name of the style.

        Returns:
            Rich Style object.
        """
        return self.color_scheme.get_style(style_name)

    def __repr__(self) -> str:
        """Get string representation."""
        return f"ThemeManager(theme={self.current_theme})"
