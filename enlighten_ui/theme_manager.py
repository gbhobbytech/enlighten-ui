"""
Theme management for Enlighten UI.
"""

from tkinter import ttk

from .palette import get_palette
from .styles import configure_styles
from .typography import create_typography


class ThemeManager:
    """
    Coordinates palette, typography and ttk styles for an application.
    """

    def __init__(
        self,
        root,
        app_name: str = "Enlighten Application",
        appearance: str = "light",
        font_size: int = 10,
        interface_scale: float = 1.0,
    ):
        self.root = root
        self.app_name = app_name

        self.appearance = appearance
        self.font_size = font_size
        self.interface_scale = interface_scale

        self.style = ttk.Style(root)

        self.palette = None
        self.typography = None

    def apply(self) -> None:
        """
        Apply the current Enlighten appearance.
        """

        resolved_appearance = self._resolve_appearance()

        self.palette = get_palette(resolved_appearance)
        self.typography = create_typography(
            self.root,
            base_size=self.font_size,
        )

        configure_styles(
            self.style,
            self.palette,
            self.typography,
            scale=self.interface_scale,
        )

        self.root.configure(
            background=self.palette.background,
        )

    def set_appearance(self, appearance: str) -> None:
        """
        Change between light and dark appearance.
        """

        appearance = appearance.lower()

        if appearance not in {"light", "dark", "system"}:
            raise ValueError(
                "appearance must be 'light', 'dark' or 'system'"
            )

        self.appearance = appearance
        self.apply()

    def set_font_size(self, size: int) -> None:
        if size < 8:
            raise ValueError("font size must be at least 8")

        self.font_size = size
        self.apply()

    def set_interface_scale(self, scale: float) -> None:
        if scale <= 0:
            raise ValueError("interface scale must be greater than zero")

        self.interface_scale = scale
        self.apply()

    def _resolve_appearance(self) -> str:
        """
        Resolve the requested appearance.

        System detection will be added through platform adapters later.
        Until then, System safely falls back to Light.
        """

        if self.appearance == "system":
            return "light"

        return self.appearance
