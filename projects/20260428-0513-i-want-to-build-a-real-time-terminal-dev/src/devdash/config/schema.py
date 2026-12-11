"""
Configuration file structure and schema.

Defines the YAML schema for all configuration options and provides
default configuration templates.
"""

from typing import Any, Dict, List, Optional


class ConfigSchema:
    """Schema definition for DevDash configuration."""

    # Default configuration values
    DEFAULTS = {
        "app": {
            "name": "DevDash",
            "refresh_interval": 1.0,
            "min_terminal_width": 80,
            "min_terminal_height": 24,
            "pause_on_startup": False,
        },
        "panels": {
            "system": {
                "enabled": True,
                "refresh_interval": 1.0,
                "priority": 5,
            },
            "processes": {
                "enabled": True,
                "refresh_interval": 2.0,
                "priority": 4,
                "top_n": 10,
                "cpu_threshold": 0.1,
                "memory_threshold_mb": 50,
            },
            "git": {
                "enabled": True,
                "refresh_interval": 5.0,
                "priority": 2,
                "scan_depth": 3,
                "root_path": "~",
            },
            "network": {
                "enabled": True,
                "refresh_interval": 1.0,
                "priority": 3,
                "interface_filter": None,
            },
            "alerts": {
                "enabled": True,
                "refresh_interval": 1.0,
                "priority": 1,
                "max_alerts": 50,
            },
        },
        "colors": {
            "green_threshold": 60,
            "yellow_threshold": 80,
            "red_threshold": 100,
            "theme": "default",
        },
        "data_retention": {
            "sparkline_seconds": 60,
            "sparkline_points": 60,
            "max_alerts": 50,
        },
        "error_handling": {
            "max_retries": 3,
            "retry_interval_seconds": 30,
            "show_error_messages": True,
        },
        "keyboard": {
            "quit_key": "q",
            "pause_key": "p",
            "refresh_key": "r",
            "focus_next_key": "tab",
        },
    }

    @staticmethod
    def validate_config(config: Dict[str, Any]) -> tuple[bool, List[str]]:
        """
        Validate configuration against schema.

        Args:
            config: Configuration dictionary to validate.

        Returns:
            Tuple of (is_valid, list_of_errors).
        """
        errors = []

        # Check required top-level keys
        required_keys = {"app", "panels", "colors"}
        missing_keys = required_keys - set(config.keys())
        if missing_keys:
            errors.append(f"Missing required sections: {missing_keys}")

        # Validate app section
        if "app" in config:
            app_config = config["app"]
            if not isinstance(app_config, dict):
                errors.append("'app' section must be a dictionary")
            else:
                if "refresh_interval" in app_config:
                    if not isinstance(app_config["refresh_interval"], (int, float)):
                        errors.append("'app.refresh_interval' must be a number")
                    elif app_config["refresh_interval"] <= 0:
                        errors.append("'app.refresh_interval' must be positive")

        # Validate panels section
        if "panels" in config:
            panels_config = config["panels"]
            if not isinstance(panels_config, dict):
                errors.append("'panels' section must be a dictionary")
            else:
                for panel_name, panel_config in panels_config.items():
                    if not isinstance(panel_config, dict):
                        errors.append(f"Panel '{panel_name}' config must be a dictionary")
                    else:
                        if "refresh_interval" in panel_config:
                            if not isinstance(panel_config["refresh_interval"], (int, float)):
                                errors.append(
                                    f"Panel '{panel_name}' refresh_interval must be a number"
                                )
                            elif panel_config["refresh_interval"] <= 0:
                                errors.append(
                                    f"Panel '{panel_name}' refresh_interval must be positive"
                                )

        # Validate colors section
        if "colors" in config:
            colors_config = config["colors"]
            if not isinstance(colors_config, dict):
                errors.append("'colors' section must be a dictionary")
            else:
                for threshold in ["green_threshold", "yellow_threshold", "red_threshold"]:
                    if threshold in colors_config:
                        value = colors_config[threshold]
                        if not isinstance(value, (int, float)):
                            errors.append(f"'colors.{threshold}' must be a number")
                        elif not (0 <= value <= 100):
                            errors.append(f"'colors.{threshold}' must be between 0 and 100")

        return len(errors) == 0, errors

    @staticmethod
    def merge_with_defaults(config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge provided config with defaults, filling in missing values.

        Args:
            config: Partial configuration dictionary.

        Returns:
            Complete configuration dictionary with defaults applied.
        """
        import copy

        merged = copy.deepcopy(ConfigSchema.DEFAULTS)

        def deep_merge(base: Dict, override: Dict) -> None:
            """Recursively merge override into base."""
            for key, value in override.items():
                if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                    deep_merge(base[key], value)
                else:
                    base[key] = value

        deep_merge(merged, config)
        return merged


def get_default_config() -> Dict[str, Any]:
    """
    Get the default configuration.

    Returns:
        Dictionary containing default configuration values.
    """
    import copy

    return copy.deepcopy(ConfigSchema.DEFAULTS)


def get_config_template() -> str:
    """
    Get a commented configuration template for users.

    Returns:
        YAML string with configuration template and comments.
    """
    return """# DevDash Configuration File
# This file configures the behavior of the DevDash terminal dashboard.
# Environment variables like $HOME and ~ are expanded in file paths.

# Application-level settings
app:
  # Name of the application (displayed in title)
  name: "DevDash"
  
  # Overall refresh interval in seconds (can be overridden per panel)
  refresh_interval: 1.0
  
  # Minimum terminal dimensions required
  min_terminal_width: 80
  min_terminal_height: 24
  
  # Start in paused state (no updates until 'p' is pressed)
  pause_on_startup: false

# Panel-specific configuration
panels:
  # System metrics panel (CPU, RAM, Disk)
  system:
    enabled: true
    refresh_interval: 1.0
    priority: 5  # Higher = shown first when space is limited

  # Top processes panel
  processes:
    enabled: true
    refresh_interval: 2.0
    priority: 4
    top_n: 10  # Show top 10 processes
    cpu_threshold: 0.1  # Show processes using >0.1% CPU
    memory_threshold_mb: 50  # Show processes using >50MB RAM

  # Git repository scanner
  git:
    enabled: true
    refresh_interval: 5.0
    priority: 2
    scan_depth: 3  # Scan up to 3 levels deep
    root_path: "~"  # Root directory to scan (supports ~ and $HOME)

  # Network I/O panel
  network:
    enabled: true
    refresh_interval: 1.0
    priority: 3
    interface_filter: null  # null = show all, or specify regex pattern

  # Alerts panel
  alerts:
    enabled: true
    refresh_interval: 1.0
    priority: 1
    max_alerts: 50  # Keep last 50 alerts in memory

# Color thresholds for metrics (in percentages)
colors:
  # Usage below this threshold is shown in green
  green_threshold: 60
  
  # Usage between green and yellow thresholds is shown in yellow
  yellow_threshold: 80
  
  # Usage above yellow threshold is shown in red
  red_threshold: 100
  
  # Color theme: 'default', 'dark', 'light'
  theme: "default"

# Data retention policies
data_retention:
  # How many seconds of sparkline data to keep
  sparkline_seconds: 60
  
  # How many data points to store per sparkline
  sparkline_points: 60
  
  # Maximum number of alerts to keep in memory
  max_alerts: 50

# Error handling configuration
error_handling:
  # Maximum number of retry attempts for failed panels
  max_retries: 3
  
  # Seconds to wait between retry attempts
  retry_interval_seconds: 30
  
  # Show error messages in the UI
  show_error_messages: true

# Keyboard controls
keyboard:
  quit_key: "q"
  pause_key: "p"
  refresh_key: "r"
  focus_next_key: "tab"
"""
