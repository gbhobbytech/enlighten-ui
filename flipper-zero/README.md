# Enlighten Tech - Flipper Zero UI standard

## Reference implementation

[A/C Master](https://github.com/gbhobbytech/flipper-ac-multi-remote), source revision [2edaa78](https://github.com/gbhobbytech/flipper-ac-multi-remote/blob/2edaa78782726b4b2a1be7dd0126beee8e641fae/gbhobbytech_ac_multi_remote.c), is the reference for button symbol geometry. The shared library is a standalone adaptation of these drawing helpers.

## Button conventions

| Input | Visual convention |
| --- | --- |
| Short OK | Filled disc, radius 2 |
| Long OK | Outlined circle, radius 3, with filled centre, radius 1 |
| Double OK | Two filled discs, centres 6 pixels apart |
| Up / Down / Left / Right | Line-drawn arrows matching A/C Master |
| Back | Text BACK |

Use symbols alongside concise action labels instead of spelling out button names wherever practical. Only show controls implemented on the current screen.

## Layout

- Use standard Flipper fonts: FontPrimary for headings, FontSecondary for menu labels and footer controls. Never simulate bold by overlapping glyphs.
- Preferred starting menu geometry: 10-pixel row spacing, 11-pixel rounded inverted selection highlight, top at text baseline minus 9 pixels, corner radius 1.
- Use white text on the selected black bar; restore black after drawing.
- Keep sufficient clearance between headers, adjacent items and footer controls. Adjust the first baseline or visible row count to suit the screen.
- Standard fullscreen canvas: 128 x 64 pixels. Footer text baseline 63 where clearance permits.
- Reuse common drawing helpers; validate each layout on physical Flipper Zero hardware.

## Integration (uFBT)

Copy `entech_ui.c`, `entech_ui.h` and the accompanying MIT licence notice into the target application repository. Keep the two source files beside the application's main C file (or include their directory in the application's source configuration). In the drawing code:

```c
#include "entech_ui.h"

// In the menu drawing function, after drawing the menu rows:
entech_menu_footer(canvas);
```

The footer draws up/down arrows and MOVE, a short-OK symbol and SELECT, and BACK. It sets FontSecondary and ColorBlack. The caller must implement the corresponding input events; this library draws controls only. Individual icon and hint helpers use the current canvas colour and font. The x coordinate for left/right arrows denotes the left edge; for up/down and OK icons, cx denotes the centre. Hint helpers take a text baseline and left starting x coordinate. For the double-OK icon, cx is the centre of the first disc.

Build with `ufbt` and test on the device with `ufbt launch`. Check all selection positions, footer clearance, label width, and navigation. The standard is reusable, but the new extracted library has not yet been compiled or tested on hardware.

## Maintenance

This directory is the master copy. Copy a known revision into each application and record the source commit when updating it, so independent application builds do not depend on a changing remote. Preserve the [MIT licence](LICENSE) with copied source.
