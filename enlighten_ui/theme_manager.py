"""
Theme management for Enlighten UI.
"""

from tkinter import ttk

from .palette import get_palette
from .platform import get_system_appearance
from .settings import SettingsStore
from .styles import configure_styles
from .tk_helpers import style_tk_widget
from .typography import create_typography


class ThemeManager:
    """
    Coordinates palette, typography, persistence
    and ttk styles for an application.
    """

    def __init__(
        self,
        root,
        app_name: str = "Enlighten Application",
        appearance: str | None = None,
        font_size: int | None = None,
        interface_scale: float | None = None,
    ):
        self.root = root
        self.app_name = app_name

        self.settings_store = SettingsStore(app_name)
        saved = self.settings_store.load()

        self.appearance = (
            appearance
            if appearance is not None
            else saved["appearance"]
        )

        self.font_size = (
            font_size
            if font_size is not None
            else saved["font_size"]
        )

        self.interface_scale = (
            interface_scale
            if interface_scale is not None
            else saved["interface_scale"]
        )

        self.style = ttk.Style(root)

        self.palette = None
        self.typography = None

        self._tk_widgets = []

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

        self._apply_registered_tk_widgets()

    def register_tk_widget(self, widget) -> None:
        """
        Register a classic Tk widget for Enlighten styling.

        Registered widgets are automatically restyled whenever
        the appearance changes.
        """
        if widget not in self._tk_widgets:
            self._tk_widgets.append(widget)

        if self.palette is not None and self.typography is not None:
            style_tk_widget(
                widget,
                self.palette,
                self.typography,
            )

    def unregister_tk_widget(self, widget) -> None:
        """
        Remove a classic Tk widget from automatic theme updates.
        """
        if widget in self._tk_widgets:
            self._tk_widgets.remove(widget)

    def _apply_registered_tk_widgets(self) -> None:
        """
        Restyle all currently registered classic Tk widgets.
        """
        active_widgets = []

        for widget in self._tk_widgets:
            try:
                if widget.winfo_exists():
                    style_tk_widget(
                        widget,
                        self.palette,
                        self.typography,
                    )
                    active_widgets.append(widget)
            except Exception:
                pass

        self._tk_widgets = active_widgets
    def save_settings(self) -> None:
        """
        Persist current appearance settings.
        """
        self.settings_store.save(
            {
                "appearance": self.appearance,
                "font_size": self.font_size,
                "interface_scale": self.interface_scale,
            }
        )

    def set_appearance(
        self,
        appearance: str,
        save: bool = True,
    ) -> None:

        appearance = appearance.lower()

        if appearance not in {"light", "dark", "system"}:
            raise ValueError(
                "appearance must be 'light', 'dark' or 'system'"
            )

        self.appearance = appearance
        self.apply()

        if save:
            self.save_settings()

    def set_font_size(
        self,
        size: int,
        save: bool = True,
    ) -> None:

        if size < 8:
            raise ValueError(
                "font size must be at least 8"
            )

        self.font_size = size
        self.apply()

        if save:
            self.save_settings()

    def set_interface_scale(
        self,
        scale: float,
        save: bool = True,
    ) -> None:

        if scale <= 0:
            raise ValueError(
                "interface scale must be greater than zero"
            )

        self.interface_scale = scale
        self.apply()

        if save:
            self.save_settings()

    def reset_settings(self) -> None:
        """
        Restore Enlighten UI defaults.
        """
        self.appearance = "light"
        self.font_size = 10
        self.interface_scale = 1.0

        self.apply()
        self.save_settings()

    def _resolve_appearance(self) -> str:
        """
        Resolve the requested appearance.

        System mode follows the host operating system preference.
        """
        if self.appearance == "system":
            return get_system_appearance()

        return self.appearance



