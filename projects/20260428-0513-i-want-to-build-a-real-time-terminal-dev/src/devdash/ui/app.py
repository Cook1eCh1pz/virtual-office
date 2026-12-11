"""
Main DevDash TUI application class.

Implements the Textual App for the DevDash terminal dashboard with
responsive grid layout, terminal size detection, and panel management.
"""

from typing import Optional, Dict, Any
from textual.app import ComposeResult, App
from textual.containers import Container
from textual.widgets import Footer, Header
from textual.binding import Binding

from devdash.ui.layout import LayoutManager
from devdash.ui.panel import Panel


class DevDashTUI(App):
    """
    Main DevDash Textual Application.

    Provides a responsive terminal UI for monitoring system metrics,
    git repositories, processes, network I/O, and alerts.
    """

    # Application metadata
    TITLE = "DevDash"
    SUB_TITLE = "Real-time Developer Dashboard"

    # Keyboard bindings
    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("p", "pause", "Pause/Resume"),
        Binding("r", "refresh", "Refresh"),
        Binding("tab", "focus_next", "Next Panel"),
        Binding("shift+tab", "focus_previous", "Previous Panel"),
    ]

    # Minimum terminal dimensions (80x24)
    MIN_TERMINAL_WIDTH = 80
    MIN_TERMINAL_HEIGHT = 24

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the DevDash TUI application.

        Args:
            config: Optional configuration dictionary.
        """
        super().__init__()
        self.config = config or {}
        self.layout_manager: Optional[LayoutManager] = None
        self.is_paused = False

    def compose(self) -> ComposeResult:
        """
        Compose the application layout.

        Yields:
            Textual widgets for the main application.
        """
        # Header with application title
        yield Header()

        # Main container for panels
        with Container(id="main-container"):
            self.layout_manager = LayoutManager(
                min_width=self.MIN_TERMINAL_WIDTH,
                min_height=self.MIN_TERMINAL_HEIGHT,
                config=self.config,
            )
            # Panels will be added by layout manager
            yield from self.layout_manager.compose_panels()

        # Footer with keyboard shortcuts
        yield Footer()

    def on_mount(self) -> None:
        """
        Handle application mount event.

        Called when the application is first mounted. Validates terminal
        size and initializes the layout.
        """
        # Check terminal size
        if self.size.width < self.MIN_TERMINAL_WIDTH or \
           self.size.height < self.MIN_TERMINAL_HEIGHT:
            self.exit(
                f"Terminal size {self.size.width}x{self.size.height} is below "
                f"minimum required {self.MIN_TERMINAL_WIDTH}x{self.MIN_TERMINAL_HEIGHT}"
            )
            return

        # Initialize layout manager if not already done
        if self.layout_manager is None:
            self.layout_manager = LayoutManager(
                min_width=self.MIN_TERMINAL_WIDTH,
                min_height=self.MIN_TERMINAL_HEIGHT,
                config=self.config,
            )

        # Initialize all panels
        self.layout_manager.initialize_panels()

    def on_resize(self) -> None:
        """
        Handle terminal resize event.

        Recalculates layout and adjusts panel visibility based on
        available space. Implements graceful degradation for small terminals.
        """
        if self.layout_manager is None:
            return

        # Check minimum size - log warning but continue with graceful degradation
        if self.size.width < self.MIN_TERMINAL_WIDTH or \
           self.size.height < self.MIN_TERMINAL_HEIGHT:
            # Implement graceful degradation: hide lower-priority panels
            # This allows the app to continue running even if terminal is too small
            pass

        # Recalculate layout with current dimensions
        self.layout_manager.recalculate_layout(
            width=self.size.width,
            height=self.size.height,
        )

    def action_pause(self) -> None:
        """
        Pause/resume application updates.

        Toggles the pause state and notifies the layout manager.
        """
        self.is_paused = not self.is_paused

        if self.layout_manager:
            self.layout_manager.set_pause_state(self.is_paused)

        # Update sub-title to show pause state
        if self.is_paused:
            self.sub_title = "⏸ Paused"
        else:
            self.sub_title = "Real-time Developer Dashboard"

    def action_refresh(self) -> None:
        """
        Force refresh all panels.

        Triggers an immediate update of all panel data.
        """
        if self.layout_manager:
            self.layout_manager.refresh_all_panels()

    def action_focus_next(self) -> None:
        """
        Focus the next panel in the layout.

        Cycles through visible panels using tab navigation.
        """
        if self.layout_manager:
            self.layout_manager.focus_next_panel()

    def action_focus_previous(self) -> None:
        """
        Focus the previous panel in the layout.

        Cycles through visible panels in reverse using shift+tab.
        """
        if self.layout_manager:
            self.layout_manager.focus_previous_panel()

    def get_terminal_size(self) -> tuple[int, int]:
        """
        Get the current terminal size.

        Returns:
            Tuple of (width, height).
        """
        return (self.size.width, self.size.height)

    def is_terminal_large_enough(self) -> bool:
        """
        Check if terminal meets minimum size requirements.

        Returns:
            True if terminal is at least 80x24, False otherwise.
        """
        return (
            self.size.width >= self.MIN_TERMINAL_WIDTH and
            self.size.height >= self.MIN_TERMINAL_HEIGHT
        )

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"DevDashTUI(size={self.size.width}x{self.size.height}, "
            f"paused={self.is_paused})"
        )
