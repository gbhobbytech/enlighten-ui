"""
Linux platform helpers.
"""

import os
from pathlib import Path


def get_config_dir() -> Path:
    """
    Return the Enlighten UI configuration directory on Linux.

    Respects XDG_CONFIG_HOME where available.
    """
    xdg_config_home = os.environ.get("XDG_CONFIG_HOME")

    if xdg_config_home:
        return Path(xdg_config_home) / "enlighten-ui"

    return Path.home() / ".config" / "enlighten-ui"
