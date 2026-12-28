# Ready OS visual design rules

**Status:** design contract for the ongoing desktop refresh. This is not a claim that every screen or icon has already been replaced.

## Direction

Ready OS should feel like a carefully maintained desktop product, not a promotional mock-up. Use familiar desktop conventions, compact controls, restrained spacing and readable typography. Avoid oversized hero labels, decorative gradients, excessive glow, random accent colours, emoji used as controls, and copy that sounds like generated marketing text.

## Colour and contrast

- System status icons are symbolic SVGs using `currentColor`. Plasma supplies the foreground colour so the same icon remains legible on light and dark surfaces.
- Do not hard-code white, black, teal or blue into symbolic status icons.
- Use the active desktop palette for surfaces and text. Do not sample arbitrary colours from a wallpaper in a status icon.
- Keep focus, hover, pressed, disabled and destructive states distinct and accessible.
- A gel-like surface is a restrained material treatment, not a neon gradient: use a solid palette-derived surface, a fine edge, and at most one subtle highlight. Never reduce text contrast to simulate glass.

## Icon rules

- Icons must be clean, small, optically balanced and recognizable at 16, 22, 24 and 32 px.
- Status icons use transparent SVG canvases and `currentColor`.
- Battery fill must reflect the named state: 0, 20, 40, 60, 80 and 100 percent variants have monotonically increasing fill widths. Charging uses a clear bolt; critical battery uses a distinct alert state.
- Wi-Fi strength must use consistent arc geometry and an increasing signal indicator. Bluetooth, display, microphone, volume and notification glyphs must share the same stroke weight and optical scale.
- Do not use raster AI icon sheets as production status icons. Use editable, reviewable SVG paths and test them against light and dark Plasma palettes.
- Application icons are separate from status glyphs and must remain recognizable at launcher size.

## Desktop layout

- The top panel is independent from the bottom task dock.
- The clock is compact, text-only and centred in the top panel. No large desktop clock card.
- The System Tray owns native Plasma controls for network, audio, Bluetooth, battery and notifications. Do not create duplicate hardware control paths.
- The dock is icon-only; task titles must never overlap application windows.
- Do not hide a panel behind windows or rely on transparent text overlays for legibility.

## Copy and interaction

Prefer short labels users already understand: “Updates”, “Network”, “Display”, “Power”. Avoid filler such as “Your system, in one place” in every window. Every enabled control must perform its stated action; otherwise show a disabled state and explain why.

## Release gate

A visual change is not accepted solely because the SVG parses. Check it at 16/22/24/32 px, on light and dark themes, at 100% and 150% scaling, with keyboard focus visible, and in a running Plasma 6 VM. Verify that battery and network states map to the real hardware state rather than a static decorative icon.
