# Cuehush handoff

Open [the brand guide](index.html). It runs locally from this folder and links to the [landing page prototype](landing.html), [marketing and launch guide](marketing.html), and [market position and SWOT](positioning.html). This checkout loads in Chrome as **Cuehush** with the crop mark icon. If you already loaded this folder, follow the [reload steps](../README.md#install-in-desktop-chrome) to pick up the new name and icon.

| I need to… | Start here |
| --- | --- |
| Share one brand image | [Overview PNG](assets/cuehush-overview.png) |
| Apply the visual identity | [Logo, type, color, and layout standards](index.html#identity), [tokens](tokens.json), and [reference CSS](brand.css) |
| Pick an icon | [Application icons and glyph catalog](index.html#glyphs). The standalone SVGs and sprite are in `assets/glyphs/`. |
| Prepare a press or social post | [Channel exports](index.html#exports) and [campaign copy](marketing.html#press) |
| Prepare a listing | [Listing draft](marketing.html#listing), [disclosure draft](marketing.html#privacy), and [release acceptance](marketing.html#launch) |
| Revisit the positioning decision | [SWOT](positioning.html) and [source research](../research_notes/Thumbnail%20extension%20market%20position/alternatives.md) |

Use SVG for scaling and design handoffs. Use the matching PNG for upload or preview. Promotional artwork is original vector illustration. The [live listing captures](index.html#listing-screenshots) have accompanying [capture notes and credits](assets/listing/README.md). Use the listing storyboards to plan any additional captures. The text in exported artwork is outlined so the images remain portable; editable copy and layout are in the source generator. The kit references local/system type and includes no font binaries.

To regenerate after editing the artwork or report, run from the project root:

```sh
python3 brand/tools/build-assets.py
python3 brand/tools/build-report.py
```

Artwork rebuilds on macOS with Python 3 and Swift/Xcode Command Line Tools. The SWOT HTML requires Pandoc and uses the Markdown report as source. The checked-in exports and HTML work without these build tools. After a change, view the revised artwork at its actual size, check the original and softened pair side by side, and keep the descriptors and release status aligned across the guide, README, and launch copy.
