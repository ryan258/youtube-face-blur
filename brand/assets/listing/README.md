# Cuehush live YouTube captures

Historical test evidence for the earlier Cuehush build. See the [Thumbnail Face Blur submission worksheet](../../submission/listing.md) for the current listing and its rights-cleared comparison.

Captured November 12, 2026 in Google Chrome 157.0.8103.51 on macOS, using a temporary signed-out profile and the unpacked Cuehush 1.0 build. Each file is an unedited, full-bleed 1280 × 800 RGB PNG from the browser viewport.

| View | Without Cuehush | With Cuehush |
| --- | --- | --- |
| [Blender Studio Videos grid](https://www.youtube.com/@BlenderStudio/videos) | [01 · Original grid](01-channel-original-1280x800.png) | [02 · Cuehush grid](02-channel-cuehush-1280x800.png) |
| [Official Blender Open Movies playlist](https://www.youtube.com/playlist?list=PL6B3937A5D230E335) | [03 · Original playlist](03-playlist-original-1280x800.png) | [04 · Cuehush playlist](04-playlist-cuehush-1280x800.png) |

For a listing draft, lead with **02 · Cuehush grid**, then show **01 · Original grid** for comparison. The playlist is a second example. [Chrome Web Store screenshot guidance](https://developer.chrome.com/docs/webstore/images#screenshots)

## Live verification

- Chrome loaded the project as **Cuehush 1.0** and displayed the new icon in its extension manager.
- On the Videos grid, all six complete thumbnail cards matched by video ID and position. Cuehush produced new images for four. The top-left and lower-left portraits show the change clearly. The two other fully visible thumbnails retained the original source and matched pixel for pixel inside the thumbnail.
- On the playlist, five complete thumbnail rows matched. Two received replacement images, including the character portrait in *Sintel*. Three retained the original source and matched pixel for pixel inside the thumbnail.
- A separate signed-out NASA channel search showed Cuehush applying blur to two visible results. YouTube reordered the results between page loads, so the matched pairs above use the Videos grid and playlist.
- The model also blurred an area in the stylized *Caminandes 2* thumbnail. The large playlist cover stayed visible. These captures show two specific desktop layouts and do not establish detection rates or performance on other pages.

## Source credit for the listing draft

The captures show material from Blender Studio and Blender Foundation, with detected regions altered by Cuehush. Blender Studio generally applies CC BY to its own published assets and identifies licensing at the asset level. The *Spring* project publishes its material under CC BY 4.0 with logo exclusions. The exact license and likeness terms for the YouTube thumbnail files in the channel-grid pair were not verified. Confirm the applicable credits and terms before using that pair in a public listing. [Blender Studio remixing guide](https://studio.blender.org/remixing/) · [Spring license](https://studio.blender.org/projects/spring/pages/about/) · [Sintel project](https://studio.blender.org/projects/sintel/)
