# Ready OS Plasma style

A compact Plasma 6 style based on the supplied file-manager reference: graphite surfaces, restrained borders, small corner radii and a low-contrast edge highlight.

The panel SVG follows KDE's documented nine-slice format. The four hint margin elements create visual insets without relying on unsupported scripting properties. The active Plasma color scheme supplies the background, text and highlight classes; the icon theme uses currentColor for status glyphs.

The solid and translucent variants are intentionally close. They avoid neon gradients and heavy blur. The system can switch between Plasma's compositing paths without changing the icon language.

Test in a live Plasma 6 session at 100% and 150% scaling, with both dark and light color schemes. SVG parsing alone does not prove that the visual margins look correct.
