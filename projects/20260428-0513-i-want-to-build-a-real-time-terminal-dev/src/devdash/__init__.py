"""
DevDash - Real-time terminal developer dashboard.

A Textual-based TUI application for monitoring system metrics, git repositories,
top processes, network I/O, and system alerts in real-time.
"""

__version__ = "0.1.0"
__author__ = "DevDash Team"
__license__ = "MIT"

from devdash.core.application import DevDashApp

__all__ = ["DevDashApp"]
