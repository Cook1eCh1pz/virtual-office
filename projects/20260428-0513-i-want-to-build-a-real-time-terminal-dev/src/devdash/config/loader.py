"""
Configuration loading and validation system.

Implements YAML parsing, validation with fallback defaults, and
error handling with user notifications.
"""

import os
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml


class ConfigError(Exception):
    """Exception raised for configuration errors."""

    pass


class ConfigLoader:
    """
    Loads and validates DevDash configuration from YAML files.

    Supports environment variable expansion and configuration validation
    with fallback to defaults.
    """

    # Default config file locations (in order of preference)
    DEFAULT_CONFIG_PATHS = [
        Path.home() / ".config" / "devdash" / "config.yaml",
        Path.home() / ".devdash.yaml",
        Path.home() / ".devdashrc",
        Path("/etc/devdash/config.yaml"),
    ]

    def __init__(self, config_path: Optional[Path] = None):
        """
        Initialize the configuration loader.

        Args:
            config_path: Optional path to a specific config file.
                        If not provided, will search default locations.
        """
        self.config_path = config_path
        self._config: Optional[Dict[str, Any]] = None
        self._errors: List[str] = []

    def find_config_file(self) -> Optional[Path]:
        """
        Find the configuration file.

        Searches default locations if no specific path was provided.

        Returns:
            Path to the config file if found, None otherwise.
        """
        if self.config_path:
            if self.config_path.exists():
                return self.config_path
            else:
                raise ConfigError(f"Config file not found: {self.config_path}")

        for path in self.DEFAULT_CONFIG_PATHS:
            if path.exists():
                return path

        return None

    def _expand_env_vars(self, value: str) -> str:
        """
        Expand environment variables and tilde in strings.

        Supports $VAR, ${VAR}, and ~ for home directory.

        Args:
            value: String that may contain environment variables or tilde.

        Returns:
            String with variables expanded.
        """
        # Expand tilde
        if value.startswith("~"):
            value = str(Path(value).expanduser())

        # Expand environment variables
        value = os.path.expandvars(value)

        return value

    def _process_paths(self, obj: Any) -> Any:
        """
        Recursively process an object to expand environment variables in paths.

        Args:
            obj: Object to process (can be dict, list, string, or other).

        Returns:
            Object with paths expanded.
        """
        if isinstance(obj, dict):
            return {key: self._process_paths(value) for key, value in obj.items()}
        elif isinstance(obj, list):
            return [self._process_paths(item) for item in obj]
        elif isinstance(obj, str) and ("~" in obj or "$" in obj):
            return self._expand_env_vars(obj)
        else:
            return obj

    def load(self) -> Dict[str, Any]:
        """
        Load and parse the configuration file.

        Returns:
            Configuration dictionary.

        Raises:
            ConfigError: If configuration cannot be loaded or is invalid.
        """
        from devdash.config.schema import ConfigSchema

        config_file = self.find_config_file()

        if not config_file:
            # No config file found, use defaults
            self._config = ConfigSchema.merge_with_defaults({})
            return self._config

        try:
            with open(config_file, "r") as f:
                file_config = yaml.safe_load(f) or {}
        except yaml.YAMLError as e:
            raise ConfigError(f"Failed to parse YAML config: {e}")
        except IOError as e:
            raise ConfigError(f"Failed to read config file: {e}")

        # Expand environment variables in paths
        file_config = self._process_paths(file_config)

        # Validate the configuration
        is_valid, errors = ConfigSchema.validate_config(file_config)

        if not is_valid:
            self._errors = errors
            # Log errors but continue with merged defaults
            for error in errors:
                print(f"Configuration warning: {error}")

        # Merge with defaults
        self._config = ConfigSchema.merge_with_defaults(file_config)

        return self._config

    def get_config(self) -> Dict[str, Any]:
        """
        Get the loaded configuration.

        Returns:
            Configuration dictionary.

        Raises:
            ConfigError: If configuration hasn't been loaded yet.
        """
        if self._config is None:
            raise ConfigError("Configuration not loaded. Call load() first.")
        return self._config

    def get_value(self, key_path: str, default: Any = None) -> Any:
        """
        Get a configuration value by dot-separated key path.

        Example: get_value("panels.system.refresh_interval")

        Args:
            key_path: Dot-separated path to the configuration value.
            default: Default value if key is not found.

        Returns:
            The configuration value, or default if not found.
        """
        if self._config is None:
            raise ConfigError("Configuration not loaded. Call load() first.")

        keys = key_path.split(".")
        value = self._config

        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default

        return value

    def get_errors(self) -> List[str]:
        """
        Get validation errors from the last load.

        Returns:
            List of error messages.
        """
        return self._errors

    def has_errors(self) -> bool:
        """Check if there were validation errors."""
        return len(self._errors) > 0

    def create_default_config(self, path: Optional[Path] = None) -> Path:
        """
        Create a default configuration file.

        Args:
            path: Path where to create the config file.
                 If not provided, uses the first default location.

        Returns:
            Path to the created config file.

        Raises:
            ConfigError: If the file cannot be created.
        """
        from devdash.config.schema import get_config_template

        if not path:
            path = self.DEFAULT_CONFIG_PATHS[0]

        # Create parent directories if needed
        path.parent.mkdir(parents=True, exist_ok=True)

        try:
            with open(path, "w") as f:
                f.write(get_config_template())
        except IOError as e:
            raise ConfigError(f"Failed to create config file: {e}")

        return path

    def __repr__(self) -> str:
        """Get string representation."""
        config_file = "not loaded"
        if self.config_path:
            config_file = str(self.config_path)
        elif self._config is not None:
            found = self.find_config_file()
            config_file = str(found) if found else "defaults"

        return f"ConfigLoader({config_file})"


def load_config(config_path: Optional[Path] = None) -> Dict[str, Any]:
    """
    Convenience function to load configuration.

    Args:
        config_path: Optional path to a specific config file.

    Returns:
        Configuration dictionary.

    Raises:
        ConfigError: If configuration cannot be loaded.
    """
    loader = ConfigLoader(config_path)
    return loader.load()
