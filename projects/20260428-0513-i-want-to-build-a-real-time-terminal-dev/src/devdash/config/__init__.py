"""
Configuration management module for DevDash.

Provides configuration schema definition, loading, validation, and
environment variable expansion.
"""

from devdash.config.loader import ConfigError, ConfigLoader, load_config
from devdash.config.schema import ConfigSchema, get_config_template, get_default_config

__all__ = [
    "ConfigError",
    "ConfigLoader",
    "load_config",
    "ConfigSchema",
    "get_config_template",
    "get_default_config",
]
