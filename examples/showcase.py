"""
Enlighten UI visual showcase.
"""

import tkinter as tk
from tkinter import ttk

from enlighten_ui import (
    AppearanceSettingsDialog,
    ThemeManager,
)

def main():
    root = tk.Tk()
    root.title("Enlighten UI Showcase")
    root.geometry("860x700")
    root.minsize(760, 560)

    theme = ThemeManager(
        root,

	app_name="Enlighten UI Showcase",
    )

    theme.apply()

    main_frame = ttk.Frame(root, padding=24)
    main_frame.pack(fill="both", expand=True)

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

    # Appearance
    ttk.Label(
        main_frame,
        text="Appearance",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 10))

    appearance_controls = ttk.Frame(main_frame)
    appearance_controls.pack(fill="x", pady=(0, 18))

    ttk.Button(
        appearance_controls,
        text="Light",
        style="Secondary.TButton",
        command=lambda: theme.set_appearance("light"),
    ).pack(side="left", padx=(0, 8))

    ttk.Button(
        appearance_controls,
        text="Dark",
        style="Secondary.TButton",
        command=lambda: theme.set_appearance("dark"),
    ).pack(side="left")

    ttk.Button(
        appearance_controls,
        text="Settings...",
        style="Accent.TButton",
        command=lambda: AppearanceSettingsDialog(
            root,
            theme,
        ),
    ).pack(side="left", padx=(8, 0))
    # Display settings
    ttk.Label(
        main_frame,
        text="Display settings",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 10))

    display_controls = ttk.Frame(main_frame)
    display_controls.pack(fill="x", pady=(0, 22))

    ttk.Label(
        display_controls,
        text="Font size",
    ).grid(row=0, column=0, sticky="w", padx=(0, 8))

    font_size_var = tk.IntVar(value=theme.font_size)

    def apply_font_size():
        try:
            value = int(font_size_var.get())
            theme.set_font_size(value)
        except (ValueError, tk.TclError):
            font_size_var.set(theme.font_size)

    font_spinbox = ttk.Spinbox(
        display_controls,
        from_=8,
        to=16,
        increment=1,
        width=5,
        textvariable=font_size_var,
        command=apply_font_size,
    )
    font_spinbox.grid(row=0, column=1, sticky="w", padx=(0, 24))
    font_spinbox.bind("<Return>", lambda event: apply_font_size())
    font_spinbox.bind("<FocusOut>", lambda event: apply_font_size())

    ttk.Label(
        display_controls,
        text="Interface scale",
    ).grid(row=0, column=2, sticky="w", padx=(0, 8))

    interface_scale_var = tk.IntVar(
        value=round(theme.interface_scale * 100)
    )

    def apply_interface_scale():
        try:
            percentage = int(interface_scale_var.get())
            percentage = max(80, min(140, percentage))
            interface_scale_var.set(percentage)
            theme.set_interface_scale(percentage / 100.0)
        except (ValueError, tk.TclError):
            interface_scale_var.set(round(theme.interface_scale * 100))

    scale_spinbox = ttk.Spinbox(
        display_controls,
        from_=80,
        to=140,
        increment=10,
        width=5,
        textvariable=interface_scale_var,
        command=apply_interface_scale,
    )
    scale_spinbox.grid(row=0, column=3, sticky="w")

    scale_spinbox.bind("<Return>", lambda event: apply_interface_scale())
    scale_spinbox.bind("<FocusOut>", lambda event: apply_interface_scale())

    ttk.Label(
        display_controls,
        text="%",
        style="Muted.TLabel",
    ).grid(row=0, column=4, sticky="w", padx=(4, 0))

    # Buttons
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

    # Classic Tk widgets
    ttk.Label(
        main_frame,
        text="Classic Tk widgets",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 10))

    classic_frame = ttk.Frame(main_frame)
    classic_frame.pack(fill="x", pady=(0, 24))

    classic_list = tk.Listbox(
        classic_frame,
        height=4,
    )
    classic_list.pack(
        side="left",
        fill="x",
        expand=True,
        padx=(0, 12),
    )

    for item in [
        "Disk image",
        "Tape file",
        "ROM image",
    ]:
        classic_list.insert(tk.END, item)

    classic_text = tk.Text(
        classic_frame,
        height=4,
        width=32,
    )
    classic_text.insert(
        "1.0",
        "Classic Tk Text widget\nTheme switching test",
    )
    classic_text.pack(
        side="left",
        fill="x",
        expand=True,
    )

    theme.register_tk_widget(classic_list)
    theme.register_tk_widget(classic_text)
    # Surface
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
        style="SurfaceSubheading.TLabel",
    ).pack(anchor="w")

    ttk.Label(
        card,
        text=(
            "Applications provide the content and meaning. "
            "Enlighten UI provides the presentation."
        ),
        style="SurfaceMuted.TLabel",
    ).pack(anchor="w", pady=(4, 0))

    # Status
    ttk.Label(
        main_frame,
        text="Status",
        style="Heading.TLabel",
    ).pack(anchor="w", pady=(0, 8))

    ttk.Label(
        main_frame,
        text="\u25CF Service available",
        foreground=theme.palette.success,
    ).pack(anchor="w")

    root.mainloop()


if __name__ == "__main__":
    main()

