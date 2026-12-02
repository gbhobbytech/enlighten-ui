# Enlighten Tech design resources

Central reference for Enlighten Tech visual standards and reusable implementation resources.

| Platform | Resources |
| --- | --- |
| Tkinter / ttk | [Python package](enlighten_ui/) and [examples](examples/) |
| Flipper Zero | [UI standard and shared C library](flipper-zero/) |

The existing Python package remains at its original path for compatibility. New platform-specific resources live in separate directories. Document and presentation style resources may be added later.

## Tkinter installation

From the repository root, use `python -m pip install .` in your application's Python environment.

## Flipper Zero

See [Flipper Zero integration instructions](flipper-zero/README.md). The C library is independent of the Python package.
