"""
UI Framework module for DevDash.

Provides Textual-based TUI components including the main application,
panel base classes, layout management, and theming.
"""

from devdash.ui.app import DevDashTUI
from devdash.ui.panel import Panel, PanelState
from devdash.ui.layout import GridLayout, LayoutManager
from devdash.ui.theme import ColorScheme, ThemeManager

__all__ = [
    "DevDashTUI",
    "Panel",
    "PanelState",
    "GridLayout",
    "LayoutManager",
    "ColorScheme",
    "ThemeManager",
]
