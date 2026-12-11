"""Entry point for DevDash application."""

import sys
from pathlib import Path

from devdash.core.application import DevDashApp


def main():
    """Main entry point for the application."""
    app = DevDashApp()
    app.run()


if __name__ == "__main__":
    main()
