# Ready OS icon theme

Original Ready OS-owned SVG icons for applications, actions, status, devices and places.

## Theme adaptation

All Ready OS-owned SVG artwork is normalised during Arch package/image assembly: fixed paint colours, including the former teal and violet details, are replaced with SVG `currentColor`. Plasma can then render the same icon artwork using the foreground colour of the active desktop theme instead of baking a dark-mode colour into the file.

The normalizer preserves `none`, transparent paints and layout geometry. This transformation is applied only to the Ready OS-owned icon theme. Third-party application logos and upstream icon artwork are not recoloured.

## Families

- `scalable/apps`: Ready OS applications and main navigation.
- `scalable/actions`: volume, search, power, notifications and common actions. Includes the standalone Ready `R` launcher mark.
- `scalable/status`: battery, network, Bluetooth and microphone status.
- `scalable/devices`: audio devices, display, keyboard, mouse and camera.
- `scalable/places`: home, folders and trash.

Original artwork is dedicated under CC0-1.0. This does not change the license of Ready OS source code, upstream apps or trademarks.
