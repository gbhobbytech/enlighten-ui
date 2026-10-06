"""
Classic Tk widget styling helpers for Enlighten UI.
"""

import tkinter as tk


def style_tk_widget(widget, palette, typography) -> None:
    """
    Apply Enlighten appearance to supported classic Tk widgets.

    Unsupported widgets are ignored safely.
    """

    try:
        if isinstance(widget, tk.Listbox):
            _style_listbox(widget, palette, typography)

        elif isinstance(widget, tk.Text):
            _style_text(widget, palette, typography)

        elif isinstance(widget, tk.Canvas):
            _style_canvas(widget, palette)

    except tk.TclError:
        # Styling must never prevent the host application from running.
        pass


def _style_listbox(widget, palette, typography) -> None:
    widget.configure(
        background=palette.surface,
        foreground=palette.text,
        selectbackground=palette.primary,
        selectforeground=palette.text_inverse,
        disabledforeground=palette.disabled_fg,
        highlightbackground=palette.border,
        highlightcolor=palette.focus,
        highlightthickness=1,
        borderwidth=0,
        relief="flat",
        font=typography.body,
    )


def _style_text(widget, palette, typography) -> None:
    widget.configure(
        background=palette.surface,
        foreground=palette.text,
        insertbackground=palette.text,
        selectbackground=palette.primary,
        selectforeground=palette.text_inverse,
        highlightbackground=palette.border,
        highlightcolor=palette.focus,
        highlightthickness=1,
        borderwidth=0,
        relief="flat",
        font=typography.body,
    )


def _style_canvas(widget, palette) -> None:
    widget.configure(
        background=palette.background,
        highlightbackground=palette.border,
        highlightcolor=palette.focus,
        highlightthickness=0,
        borderwidth=0,
    )
