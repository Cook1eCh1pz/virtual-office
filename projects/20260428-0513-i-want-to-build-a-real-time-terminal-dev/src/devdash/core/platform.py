"""
Cross-platform compatibility layer for Windows/Linux support.

This module provides platform detection and abstraction for system-specific
operations using psutil and standard library utilities.
"""

import platform
import sys
from enum import Enum
from typing import Optional


class PlatformType(Enum):
    """Enumeration of supported platforms."""

    WINDOWS = "windows"
    LINUX = "linux"
    MACOS = "macos"
    UNKNOWN = "unknown"


class PlatformDetector:
    """
    Detects and provides information about the current platform.

    Supports Windows, Linux, and macOS with graceful fallback for unknown platforms.
    """

    def __init__(self) -> None:
        """Initialize platform detector."""
        self._platform_type = self._detect_platform()
        self._system = platform.system()
        self._release = platform.release()
        self._version = platform.version()
        self._machine = platform.machine()

    def _detect_platform(self) -> PlatformType:
        """
        Detect the current platform type.

        Returns:
            PlatformType: The detected platform type.
        """
        system = platform.system().lower()

        if system == "windows":
            return PlatformType.WINDOWS
        elif system == "linux":
            return PlatformType.LINUX
        elif system == "darwin":
            return PlatformType.MACOS
        else:
            return PlatformType.UNKNOWN

    @property
    def platform_type(self) -> PlatformType:
        """Get the detected platform type."""
        return self._platform_type

    @property
    def is_windows(self) -> bool:
        """Check if running on Windows."""
        return self._platform_type == PlatformType.WINDOWS

    @property
    def is_linux(self) -> bool:
        """Check if running on Linux."""
        return self._platform_type == PlatformType.LINUX

    @property
    def is_macos(self) -> bool:
        """Check if running on macOS."""
        return self._platform_type == PlatformType.MACOS

    @property
    def system(self) -> str:
        """Get the system name (e.g., 'Windows', 'Linux', 'Darwin')."""
        return self._system

    @property
    def release(self) -> str:
        """Get the system release (e.g., '10.0.19041' for Windows)."""
        return self._release

    @property
    def version(self) -> str:
        """Get the system version string."""
        return self._version

    @property
    def machine(self) -> str:
        """Get the machine architecture (e.g., 'x86_64', 'AMD64')."""
        return self._machine

    @property
    def python_version(self) -> str:
        """Get the Python version string."""
        return platform.python_version()

    @property
    def python_implementation(self) -> str:
        """Get the Python implementation (e.g., 'CPython')."""
        return platform.python_implementation()

    def get_info_dict(self) -> dict:
        """
        Get platform information as a dictionary.

        Returns:
            dict: Dictionary containing all platform information.
        """
        return {
            "platform_type": self._platform_type.value,
            "system": self._system,
            "release": self._release,
            "version": self._version,
            "machine": self._machine,
            "python_version": self.python_version,
            "python_implementation": self.python_implementation,
        }

    def __repr__(self) -> str:
        """Get string representation of platform detector."""
        return (
            f"PlatformDetector({self._platform_type.value}, "
            f"{self._system} {self._release})"
        )


# Global platform detector instance
_platform_detector: Optional[PlatformDetector] = None


def get_platform_detector() -> PlatformDetector:
    """
    Get or create the global platform detector instance.

    This function uses lazy initialization to create a singleton
    platform detector on first call.

    Returns:
        PlatformDetector: The global platform detector instance.
    """
    global _platform_detector
    if _platform_detector is None:
        _platform_detector = PlatformDetector()
    return _platform_detector


def reset_platform_detector() -> None:
    """
    Reset the global platform detector instance.

    Useful for testing purposes to force re-detection.
    """
    global _platform_detector
    _platform_detector = None
