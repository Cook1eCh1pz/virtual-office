"""
Responsive grid layout system with graceful degradation.

Implements responsive layout calculations, panel sizing, priority-based
panel visibility, and dynamic recalculation on terminal resize.
"""

from typing import List, Optional, Dict, Any, Tuple
from dataclasses import dataclass
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Static
from textual.widget import Widget
from textual.app import ComposeResult

from devdash.ui.panel import Panel, PanelConfig, PanelState


@dataclass
class PanelLayout:
    """Layout information for a single panel."""

    panel_id: str
    visible: bool
    width: int
    height: int
    row: int
    col: int

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"PanelLayout({self.panel_id}, visible={self.visible}, "
            f"size={self.width}x{self.height}, pos=({self.row},{self.col}))"
        )


class GridLayout:
    """
    Responsive grid layout calculator.

    Calculates panel positions and sizes based on available terminal space
    and panel priorities.
    """

    # Panel priority order (higher = shown first when space is limited)
    PANEL_PRIORITY_ORDER = {
        "system": 5,
        "processes": 4,
        "network": 3,
        "git": 2,
        "alerts": 1,
    }

    # Minimum panel dimensions
    MIN_PANEL_WIDTH = 20
    MIN_PANEL_HEIGHT = 5

    # Panel proportion targets (when all panels visible)
    PANEL_PROPORTIONS = {
        "system": 0.25,    # 25% of space
        "processes": 0.25,  # 25% of space
        "network": 0.20,    # 20% of space
        "git": 0.20,        # 20% of space
        "alerts": 0.10,     # 10% of space
    }

    def __init__(
        self,
        min_width: int = 80,
        min_height: int = 24,
        config: Optional[Dict[str, Any]] = None,
    ):
        """
        Initialize the grid layout calculator.

        Args:
            min_width: Minimum terminal width.
            min_height: Minimum terminal height.
            config: Optional configuration dictionary.
        """
        self.min_width = min_width
        self.min_height = min_height
        self.config = config or {}
        self._current_width = min_width
        self._current_height = min_height
        self._panel_layouts: Dict[str, PanelLayout] = {}

    def calculate_layout(
        self,
        available_width: int,
        available_height: int,
        enabled_panels: List[str],
        panel_priorities: Optional[Dict[str, int]] = None,
    ) -> Dict[str, PanelLayout]:
        """
        Calculate layout for all panels.

        Implements graceful degradation: hides lower-priority panels
        if space is insufficient.

        Args:
            available_width: Available width in characters.
            available_height: Available height in lines.
            enabled_panels: List of panel IDs that are enabled.
            panel_priorities: Optional override for panel priorities.

        Returns:
            Dictionary mapping panel IDs to PanelLayout objects.
        """
        self._current_width = available_width
        self._current_height = available_height

        # Use provided priorities or defaults
        priorities = panel_priorities or self.PANEL_PRIORITY_ORDER

        # Sort panels by priority (highest first)
        sorted_panels = sorted(
            enabled_panels,
            key=lambda p: priorities.get(p, 0),
            reverse=True,
        )

        # Try to fit all panels, removing lower-priority ones if needed
        visible_panels = self._determine_visible_panels(
            sorted_panels,
            available_width,
            available_height,
        )

        # Calculate positions and sizes for visible panels
        layouts = self._calculate_panel_sizes(
            visible_panels,
            available_width,
            available_height,
        )

        self._panel_layouts = layouts
        return layouts

    def _determine_visible_panels(
        self,
        sorted_panels: List[str],
        available_width: int,
        available_height: int,
    ) -> List[str]:
        """
        Determine which panels can be displayed.

        Implements priority-based graceful degradation.

        Args:
            sorted_panels: Panels sorted by priority (highest first).
            available_width: Available width.
            available_height: Available height.

        Returns:
            List of panel IDs that can be displayed.
        """
        visible = []
        used_height = 0

        for panel_id in sorted_panels:
            # Check if we have space for this panel
            if used_height + self.MIN_PANEL_HEIGHT <= available_height:
                visible.append(panel_id)
                # Estimate height (will be exact in size calculation)
                used_height += self.MIN_PANEL_HEIGHT

        return visible

    def _calculate_panel_sizes(
        self,
        visible_panels: List[str],
        available_width: int,
        available_height: int,
    ) -> Dict[str, PanelLayout]:
        """
        Calculate exact sizes and positions for visible panels.

        Args:
            visible_panels: List of visible panel IDs.
            available_width: Available width.
            available_height: Available height.

        Returns:
            Dictionary of panel layouts.
        """
        layouts = {}

        if not visible_panels:
            return layouts

        # Calculate height per panel
        total_available_height = available_height - 2  # Account for borders
        height_per_panel = total_available_height // len(visible_panels)
        height_per_panel = max(height_per_panel, self.MIN_PANEL_HEIGHT)

        # Width is full available width minus borders
        panel_width = available_width - 2

        # Distribute height, giving extra to last panel
        for i, panel_id in enumerate(visible_panels):
            height = height_per_panel
            if i == len(visible_panels) - 1:
                # Last panel gets remaining height
                height = total_available_height - (height_per_panel * (len(visible_panels) - 1))

            layout = PanelLayout(
                panel_id=panel_id,
                visible=True,
                width=panel_width,
                height=height,
                row=i,
                col=0,
            )
            layouts[panel_id] = layout

        # Mark hidden panels
        all_panels = list(self.PANEL_PRIORITY_ORDER.keys())
        for panel_id in all_panels:
            if panel_id not in visible_panels:
                layouts[panel_id] = PanelLayout(
                    panel_id=panel_id,
                    visible=False,
                    width=0,
                    height=0,
                    row=0,
                    col=0,
                )

        return layouts

    def get_panel_layout(self, panel_id: str) -> Optional[PanelLayout]:
        """
        Get layout information for a specific panel.

        Args:
            panel_id: The panel ID.

        Returns:
            PanelLayout object or None if not found.
        """
        return self._panel_layouts.get(panel_id)

    def get_all_layouts(self) -> Dict[str, PanelLayout]:
        """
        Get all current panel layouts.

        Returns:
            Dictionary of all panel layouts.
        """
        return self._panel_layouts.copy()

    def __repr__(self) -> str:
        """Get string representation."""
        visible_count = sum(1 for l in self._panel_layouts.values() if l.visible)
        return (
            f"GridLayout({self._current_width}x{self._current_height}, "
            f"visible_panels={visible_count})"
        )


class LayoutManager:
    """
    Manages the overall layout and panel lifecycle.

    Coordinates between the grid layout calculator, panels, and the
    Textual app.
    """

    def __init__(
        self,
        min_width: int = 80,
        min_height: int = 24,
        config: Optional[Dict[str, Any]] = None,
    ):
        """
        Initialize the layout manager.

        Args:
            min_width: Minimum terminal width.
            min_height: Minimum terminal height.
            config: Optional configuration dictionary.
        """
        self.min_width = min_width
        self.min_height = min_height
        self.config = config or {}
        self.grid_layout = GridLayout(min_width, min_height, config)
        self._panels: Dict[str, Panel] = {}
        self._focused_panel: Optional[Panel] = None
        self._is_paused = False

    def register_panel(self, panel: Panel) -> None:
        """
        Register a panel with the layout manager.

        Args:
            panel: The Panel to register.
        """
        self._panels[panel.config.panel_id] = panel
        # Set first registered panel as focused
        if self._focused_panel is None:
            self._focused_panel = panel
            panel.set_focused(True)

    def unregister_panel(self, panel_id: str) -> None:
        """
        Unregister a panel.

        Args:
            panel_id: The ID of the panel to unregister.
        """
        if panel_id in self._panels:
            panel = self._panels[panel_id]
            # Clear focus if this was the focused panel
            if self._focused_panel is panel:
                self._focused_panel = None
            del self._panels[panel_id]

    def compose_panels(self) -> ComposeResult:
        """
        Compose panels for the Textual app.

        Yields:
            Panel widgets.
        """
        # Yield all registered panels in priority order
        for panel_id in sorted(
            self._panels.keys(),
            key=lambda p: self._panels[p].config.priority,
            reverse=True
        ):
            yield self._panels[panel_id]

    def initialize_panels(self) -> None:
        """Initialize all registered panels."""
        for panel in self._panels.values():
            # Panels will be initialized asynchronously by the app
            # Mark them as initializing
            panel.state = PanelState.INITIALIZING

    def recalculate_layout(self, width: int, height: int) -> None:
        """
        Recalculate layout based on new terminal dimensions.

        Args:
            width: New terminal width.
            height: New terminal height.
        """
        # Get enabled panels
        enabled_panels = [
            panel_id for panel_id, panel in self._panels.items()
            if panel.config.enabled
        ]

        # Calculate new layout
        layouts = self.grid_layout.calculate_layout(
            width,
            height,
            enabled_panels,
        )

        # Update panel visibility
        for panel_id, layout in layouts.items():
            if panel_id in self._panels:
                panel = self._panels[panel_id]
                if layout.visible:
                    if panel.state == PanelState.HIDDEN:
                        panel.state = PanelState.ACTIVE
                    # Update panel size
                    panel.styles.width = layout.width
                    panel.styles.height = layout.height
                else:
                    panel.state = PanelState.HIDDEN

    def set_pause_state(self, paused: bool) -> None:
        """
        Set pause state for all panels.

        Args:
            paused: True to pause, False to resume.
        """
        self._is_paused = paused
        for panel in self._panels.values():
            panel.set_paused(paused)

    def refresh_all_panels(self) -> None:
        """Trigger refresh of all panels."""
        for panel in self._panels.values():
            if panel.is_active():
                # Trigger update (would be async in real implementation)
                pass

    def focus_next_panel(self) -> None:
        """Focus the next visible panel."""
        visible_panels = [
            p for p in self._panels.values()
            if p.state != PanelState.HIDDEN
        ]

        if not visible_panels:
            return

        # Find current focused panel
        try:
            current_index = visible_panels.index(self._focused_panel)
        except (ValueError, TypeError):
            current_index = -1

        # Clear current focus
        if self._focused_panel is not None:
            self._focused_panel.set_focused(False)

        # Move to next
        next_index = (current_index + 1) % len(visible_panels)
        self._focused_panel = visible_panels[next_index]
        self._focused_panel.set_focused(True)

    def focus_previous_panel(self) -> None:
        """Focus the previous visible panel."""
        visible_panels = [
            p for p in self._panels.values()
            if p.state != PanelState.HIDDEN
        ]

        if not visible_panels:
            return

        # Find current focused panel
        try:
            current_index = visible_panels.index(self._focused_panel)
        except (ValueError, TypeError):
            current_index = 0

        # Clear current focus
        if self._focused_panel is not None:
            self._focused_panel.set_focused(False)

        # Move to previous
        prev_index = (current_index - 1) % len(visible_panels)
        self._focused_panel = visible_panels[prev_index]
        self._focused_panel.set_focused(True)

    def get_panel_layout(self, panel_id: str) -> Optional[PanelLayout]:
        """
        Get layout for a specific panel.

        Args:
            panel_id: The panel ID.

        Returns:
            PanelLayout or None.
        """
        return self.grid_layout.get_panel_layout(panel_id)

    def get_visible_panels(self) -> List[str]:
        """
        Get list of visible panel IDs.

        Returns:
            List of visible panel IDs.
        """
        return [
            panel_id for panel_id, layout in self.grid_layout.get_all_layouts().items()
            if layout.visible
        ]

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"LayoutManager(panels={len(self._panels)}, "
            f"paused={self._is_paused})"
        )
