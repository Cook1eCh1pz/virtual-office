"""
Abstract Panel base class and panel state management.

Provides the foundation for all dashboard panels with lifecycle management,
state handling, and focus indicators.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Optional
from textual.widget import Widget
from textual.widgets import Static
from rich.panel import Panel as RichPanel
from rich.text import Text


class PanelState(Enum):
    """
    Enumeration of panel states.

    States represent different stages of a panel's lifecycle.
    """

    INITIALIZING = "initializing"
    ACTIVE = "active"
    ERROR = "error"
    PAUSED = "paused"
    HIDDEN = "hidden"


@dataclass
class PanelConfig:
    """Configuration for a panel."""

    name: str
    panel_id: str
    enabled: bool = True
    refresh_interval: float = 1.0
    priority: int = 5
    min_width: int = 20
    min_height: int = 5

    def __post_init__(self) -> None:
        """Validate configuration after initialization."""
        if not self.name or not isinstance(self.name, str):
            raise ValueError("name must be a non-empty string")
        if not self.panel_id or not isinstance(self.panel_id, str):
            raise ValueError("panel_id must be a non-empty string")
        if self.refresh_interval <= 0:
            raise ValueError("refresh_interval must be positive")
        if self.min_width <= 0:
            raise ValueError("min_width must be positive")
        if self.min_height <= 0:
            raise ValueError("min_height must be positive")

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"PanelConfig({self.name}, interval={self.refresh_interval}s, "
            f"priority={self.priority})"
        )


class Panel(Widget, ABC):
    """
    Abstract base class for all DevDash panels.

    Provides lifecycle management, state handling, and common functionality
    for system metrics, processes, git, network, and alerts panels.
    """

    def __init__(
        self,
        config: PanelConfig,
        name: Optional[str] = None,
        id: Optional[str] = None,
    ):
        """
        Initialize a panel.

        Args:
            config: PanelConfig with panel settings.
            name: Optional name override.
            id: Optional ID override.
        """
        super().__init__(name=name, id=id or config.panel_id)
        self.config = config
        self.state = PanelState.INITIALIZING
        self._is_focused = False
        self._error_message: Optional[str] = None
        self._last_update_data: Optional[Dict[str, Any]] = None
        self._update_count = 0

    async def initialize(self) -> None:
        """
        Initialize the panel.

        Called once when the panel is first created. Override in subclasses
        to perform initialization tasks.
        """
        self.state = PanelState.ACTIVE

    async def update(self) -> None:
        """
        Update panel data.

        Called periodically based on refresh_interval. Subclasses must
        implement this to fetch and display current data.
        """
        pass

    async def cleanup(self) -> None:
        """
        Clean up panel resources.

        Called when the panel is being destroyed or hidden. Override in
        subclasses to perform cleanup tasks.
        """
        self.state = PanelState.HIDDEN

    def set_error(self, error_message: str) -> None:
        """
        Set the panel to error state.

        Args:
            error_message: Description of the error.
        """
        self.state = PanelState.ERROR
        self._error_message = error_message

    def clear_error(self) -> None:
        """Clear the error state and return to active."""
        if self.state == PanelState.ERROR:
            self.state = PanelState.ACTIVE
            self._error_message = None

    def set_paused(self, paused: bool) -> None:
        """
        Set the pause state.

        Args:
            paused: True to pause updates, False to resume.
        """
        if paused:
            self.state = PanelState.PAUSED
        else:
            self.state = PanelState.ACTIVE

    def set_focused(self, focused: bool) -> None:
        """
        Set the focus state and update visual indicator.

        Args:
            focused: True if panel should be focused.
        """
        self._is_focused = focused
        self._update_focus_indicator()

    def _update_focus_indicator(self) -> None:
        """Update the visual focus indicator (border style)."""
        if self._is_focused:
            # Use a highlighted border style
            self.styles.border = ("solid", "bright_blue")
        else:
            # Use a normal border style
            self.styles.border = ("solid", "gray")

    def get_state(self) -> PanelState:
        """
        Get the current panel state.

        Returns:
            Current PanelState.
        """
        return self.state

    def is_active(self) -> bool:
        """
        Check if panel is in active state.

        Returns:
            True if state is ACTIVE, False otherwise.
        """
        return self.state == PanelState.ACTIVE

    def is_paused(self) -> bool:
        """
        Check if panel is paused.

        Returns:
            True if state is PAUSED, False otherwise.
        """
        return self.state == PanelState.PAUSED

    def is_in_error(self) -> bool:
        """
        Check if panel is in error state.

        Returns:
            True if state is ERROR, False otherwise.
        """
        return self.state == PanelState.ERROR

    def is_visible(self) -> bool:
        """
        Check if panel should be visible.

        Returns:
            True if panel is not hidden, False otherwise.
        """
        return self.state != PanelState.HIDDEN

    def get_error_message(self) -> Optional[str]:
        """
        Get the current error message.

        Returns:
            Error message if in error state, None otherwise.
        """
        return self._error_message

    def get_title(self) -> str:
        """
        Get the panel title.

        Override this method to provide dynamic titles with metrics.

        Returns:
            Panel title string.
        """
        return self.config.name

    def render(self) -> RichPanel:
        """
        Render the panel content.

        Returns:
            Rich Panel widget with formatted content.
        """
        title = self.get_title()

        # Add focus indicator to title
        if self._is_focused:
            title = f"[bold blue]{title}[/bold blue]"

        # Render error state
        if self.is_in_error():
            content = Text(
                f"❌ Error: {self._error_message}",
                style="bold red",
            )
            return RichPanel(
                content,
                title=title,
                border_style="red",
                expand=False,
            )

        # Render paused state
        if self.is_paused():
            content = Text(
                "⏸ Updates paused",
                style="yellow",
            )
            return RichPanel(
                content,
                title=title,
                border_style="yellow",
                expand=False,
            )

        # Render initializing state
        if self.state == PanelState.INITIALIZING:
            content = Text(
                "⏳ Initializing...",
                style="cyan",
            )
            return RichPanel(
                content,
                title=title,
                border_style="cyan",
                expand=False,
            )

        # Render active content (implemented by subclasses)
        return RichPanel(
            self._render_content(),
            title=title,
            border_style="bright_blue" if self._is_focused else "gray",
            expand=False,
        )

    @abstractmethod
    def _render_content(self) -> Any:
        """
        Render the panel's main content.

        Subclasses MUST implement this method to provide custom content.

        Returns:
            Rich renderable object.
        """
        pass

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"Panel({self.config.name}, state={self.state.value}, "
            f"focused={self._is_focused})"
        )
