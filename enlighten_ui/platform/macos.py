"""
macOS platform helpers.
"""

from pathlib import Path


def get_config_dir() -> Path:
    """
    Return the Enlighten UI configuration directory on macOS.
    """
    return (
        Path.home()
        / "Library"
        / "Application Support"
        / "Enlighten UI"
    )
