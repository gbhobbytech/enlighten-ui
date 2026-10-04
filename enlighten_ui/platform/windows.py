"""
Windows platform helpers.
"""

import os
from pathlib import Path


def get_config_dir() -> Path:
    """
    Return the Enlighten UI configuration directory on Windows.
    """
    appdata = os.environ.get("APPDATA")

    if appdata:
        return Path(appdata) / "Enlighten UI"

    return Path.home() / "AppData" / "Roaming" / "Enlighten UI"
