"""
Main DevDash application class.

Provides the core application structure and initialization.
"""

from typing import Optional


class DevDashApp:
    """
    Main DevDash application class.

    Serves as the entry point for the application and manages
    overall application state and lifecycle.
    """

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize the DevDash application.

        Args:
            config_path: Optional path to a configuration file.
        """
        self.config_path = config_path
        self.is_running = False

    def run(self) -> None:
        """
        Run the DevDash application.

        This is the main entry point for the application.
        """
        self.is_running = True
        # Application implementation will be added in subsequent tasks

    def stop(self) -> None:
        """Stop the DevDash application."""
        self.is_running = False

    def __repr__(self) -> str:
        """Get string representation."""
        return f"DevDashApp(config={self.config_path}, running={self.is_running})"
