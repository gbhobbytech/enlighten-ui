"""
Enlighten UI visual showcase.
"""

import tkinter as tk
from tkinter import ttk

from enlighten_ui import ThemeManager


def main():
    root = tk.Tk()
    root.title("Enlighten UI Showcase")
    root.geometry("820x620")
    root.minsize(720, 520)

    theme = ThemeManager(
        root,
        app_name="Enlighten UI Showcase",
        appearance="light",
    )

    theme.apply()

    main_frame = ttk.Frame(root, padding=24)
    main_frame.pack(fill="both", expand=True)

    # Header
    ttk.Label(
        main_frame,
        text="Enlighten UI",
        style="HeadingLarge.TLabel",
    ).pack(anchor="w")

    ttk.Label(
        main_frame,
        text="Reusable presentation layer for Tkinter applications",
        style="Muted.TLabel",
    ).pack(anchor="w", pady=(2, 20))

    # Appearance controls
    controls = ttk.Frame(main_frame)
    controls.pack(fill="x", pady=(0, 20))

    ttk.Button(
        controls,
        text="Light",
        style="Secondary.TButton",
        command=lambda: theme.set_appearance("light"),
    ).pack(side="left", padx=(0, 8))

    ttk.Button(
        controls,
        text="Dark",
        style="Secondary.TButton",
        command=lambda: theme.set_appearance("dark"),
    ).pack(side="left")

    # Buttons section
    ttk.Label(
        main_frame,
        text="Buttons",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 10))

    buttons = ttk.Frame(main_frame)
    buttons.pack(fill="x", pady=(0, 24))

    ttk.Button(
        buttons,
        text="Primary",
        style="Primary.TButton",
    ).pack(side="left", padx=(0, 8))

    ttk.Button(
        buttons,
        text="Secondary",
        style="Secondary.TButton",
    ).pack(side="left", padx=(0, 8))

    ttk.Button(
        buttons,
        text="Accent",
        style="Accent.TButton",
    ).pack(side="left", padx=(0, 8))

    ttk.Button(
        buttons,
        text="Danger",
        style="Danger.TButton",
    ).pack(side="left", padx=(0, 8))

    disabled_button = ttk.Button(
        buttons,
        text="Disabled",
        style="Primary.TButton",
    )
    disabled_button.state(["disabled"])
    disabled_button.pack(side="left")

    # Inputs
    ttk.Label(
        main_frame,
        text="Inputs",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 10))

    inputs = ttk.Frame(main_frame)
    inputs.pack(fill="x", pady=(0, 24))

    name_entry = ttk.Entry(inputs, width=30)
    name_entry.insert(0, "Example text")
    name_entry.pack(side="left", padx=(0, 12))

    combo = ttk.Combobox(
        inputs,
        values=[
            "First option",
            "Second option",
            "Third option",
        ],
        state="readonly",
        width=20,
    )
    combo.current(0)
    combo.pack(side="left")

    # Selection controls
    selections = ttk.Frame(main_frame)
    selections.pack(fill="x", pady=(0, 24))

    check_value = tk.BooleanVar(value=True)

    ttk.Checkbutton(
        selections,
        text="Enable feature",
        variable=check_value,
    ).pack(side="left", padx=(0, 20))

    radio_value = tk.StringVar(value="one")

    ttk.Radiobutton(
        selections,
        text="Option one",
        value="one",
        variable=radio_value,
    ).pack(side="left", padx=(0, 12))

    ttk.Radiobutton(
        selections,
        text="Option two",
        value="two",
        variable=radio_value,
    ).pack(side="left")

    # Card example
    ttk.Label(
        main_frame,
        text="Surface",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 10))

    card = ttk.Frame(
        main_frame,
        style="Card.TFrame",
        padding=18,
    )
    card.pack(fill="x", pady=(0, 24))

    ttk.Label(
        card,
        text="Reusable surface",
        style="Surface.TLabel",
        font=theme.typography.subheading,
    ).pack(anchor="w")

    ttk.Label(
        card,
        text=(
            "Applications provide the content and meaning. "
            "Enlighten UI provides the presentation."
        ),
        style="SurfaceMuted.TLabel",
    ).pack(anchor="w", pady=(4, 0))

    # Status example
    ttk.Label(
        main_frame,
        text="Status",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 8))

    ttk.Label(
        main_frame,
        text="● Service available",
        foreground=theme.palette.success,
    ).pack(anchor="w")

    root.mainloop()


if __name__ == "__main__":
    main()
