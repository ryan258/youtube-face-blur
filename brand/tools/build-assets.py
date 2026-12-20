#!/usr/bin/env python3
"""Build Cuehush vector masters and PNG exports with Swift on macOS."""
from html import escape
from pathlib import Path
import json
import os
import re
import subprocess
import tempfile

BRAND = Path(__file__).resolve().parents[1]
INK, BONE, TEAL, ORANGE = "#142B2E", "#F5F2E9", "#C5EAE0", "#AE3D28"
MOSS, LINE, WHITE, PEACH = "#475E5B", "#D7DFD6", "#FFFFFF", "#F8D5C5"
NAME = "Cuehush"
DISPLAY, MONO = "AvenirNext-DemiBold", "Menlo-Regular"
REQUESTS, VECTORS, EXPORTS = [], [], []


def rect(x, y, w, h, fill, radius=0, **attrs):
    extra = "".join(f' {key.replace("_", "-")}="{value}"' for key, value in attrs.items())
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"{extra}/>'


def circle(x, y, r, fill, **attrs):
    extra = "".join(f' {key.replace("_", "-")}="{value}"' for key, value in attrs.items())
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{extra}/>'


def path(d, fill, **attrs):
    extra = "".join(f' {key.replace("_", "-")}="{value}"' for key, value in attrs.items())
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def group(inner, transform):
    return f'<g transform="{transform}">{inner}</g>'


def place(inner, x, y, scale=1):
    return group(inner, f"translate({x} {y}) scale({scale})")


def text(x, y, copy, size, color=INK, *, font=DISPLAY, tracking=0):
    idx = len(REQUESTS)
    REQUESTS.append(dict(content=copy, font=font, size=size, x=x, y=y, tracking=tracking))
    return f'<g aria-hidden="true"><path fill="{color}" d="@@{idx}@@"/></g>'


def label(x, y, copy, size=14, color=MOSS):
    return text(x, y, copy, size, color, font=MONO, tracking=size * .075)


def vector(name, w, h, title, desc, body, *, png=False, opaque=False):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           'role="img" aria-labelledby="title desc">\n'
           f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>\n'
           f'{body}\n</svg>\n')
    VECTORS.append((BRAND / f"{name}.svg", svg))
    if png:
        EXPORTS.append((BRAND / f"{name}.svg", BRAND / f"{name}.png", w, h, opaque))


# The glyph balances a 16:11 crop frame with three shortening horizontal marks.
CORNERS = "M19 11H10Q6 11 6 15V22M45 11H54Q58 11 58 15V22M6 42V49Q6 53 10 53H19M58 42V49Q58 53 54 53H45"


def mark(color=INK, accent=None, small=False):
    d = "M21 26H43M25 38H39" if small else "M20 22H44M23 32H41M26 42H38"
    return (path(CORNERS, "none", stroke=color, stroke_width=4.5 if not small else 5.6, stroke_linecap="round") +
            path(d, "none", stroke=accent or color, stroke_width=4.5 if not small else 5.6, stroke_linecap="round"))


def lockup(x, y, size=1, reverse=False, mono=False):
    fg, ac = (BONE, TEAL) if reverse else (INK, ORANGE)
    return place(mark(fg, fg if mono else ac) + text(83, 47, NAME, 47, fg, tracking=-1.8), x, y, size)


for name, color, accent in (("mark", INK, ORANGE), ("mark-ink", INK, INK), ("mark-reverse", BONE, TEAL)):
    vector(f"assets/logos/{name}", 64, 64, "Cuehush mark", "Four crop corners around three fading horizontal strokes.",
           mark(color, accent))
for name, rev, mono in (("primary", False, False), ("reverse", True, False), ("one-color", False, True)):
    vector(f"assets/logos/{name}", 305, 80, f"Cuehush {name} logo", "Crop mark followed by the Cuehush wordmark.",
           lockup(8, 8, reverse=rev, mono=mono), png=name in ("primary", "reverse"))
vector("assets/logos/stacked", 270, 164, "Cuehush stacked logo", "Cuehush wordmark centered under the crop mark.",
       place(mark(INK, ORANGE), 95, 8, 1.25) + text(26, 134, NAME, 58, tracking=-1.9))
vector("assets/logos/app-tile", 64, 64, "Cuehush app tile", "Mint and cream crop mark on rounded dark green tile.",
       rect(0, 0, 64, 64, INK, 13) + place(mark(BONE, TEAL), 8, 8, .75))
for size in (16, 32, 48, 128, 256, 512):
    margin = {16: 1, 32: 2, 48: 4, 128: 16, 256: 24, 512: 48}[size]
    draw = size - 2 * margin
    name = f"assets/icons/icon-{size}.png"
    EXPORTS.append((None, BRAND / name, size, size, False))
    EXPORTS[-1] += (rect(margin, margin, draw, draw, INK, draw * .2) +
                    place(mark(BONE, TEAL, small=size <= 32), margin + draw * .11, margin + draw * .11, draw * .78 / 64),)

# The glyph kit uses a consistent 24 px box, 1.75 px strokes, round ends.
GLYPHS = {
    "face-soften": ("Face blur", "Detected face region was softened", "M8 4H5a1 1 0 0 0-1 1v3m12-4h3a1 1 0 0 1 1 1v3M4 16v3a1 1 0 0 0 1 1h3m12-4v3a1 1 0 0 1-1 1h-3M8 8h8m-7 4h6m-5 4h4"),
    "thumbnail": ("Thumbnail", "A video preview or retained image context", "M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm-1 11 5-5 4 4 3-3 6 5m-6-8h.01"),
    "compare": ("Before and after", "Pair showing original and softened samples", "M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1ZM12 5v14m-6-7h3m6-2h3m-3 4h3"),
    "device": ("Runs on device", "The detector runs in the browser", "M5 4h14a1 1 0 0 1 1 1v11H4V5a1 1 0 0 1 1-1ZM4 16l-2 4h20l-2-4m-11-6 2 2 4-4"),
    "source": ("Source code", "Link to the source repository", "m8 7-5 5 5 5m8-10 5 5-5 5m-2-13-4 16"),
    "download": ("Download", "Download an actual file", "M12 3v12m-4-4 4 4 4-4M4 16v4h16v-4"),
    "install": ("Install steps", "Open the local installation instructions", "M4 4h16v16H4ZM4 8h16m-8 3v6m-3-3h6"),
    "refresh": ("Refresh", "Reload the page or retry a documented step", "M20 5v5h-5M20 10a8 8 0 1 0-.4 5"),
    "external": ("External link", "Opens another site", "M13 4h7v7m0-7-9 9m-1-7H5a1 1 0 0 0-1 1v12a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-5"),
    "info": ("Information", "A limitation or explanation", "M12 3a9 9 0 1 1 0 18 9 9 0 0 1 0-18Zm0 8v5m0-8h.01"),
    "warning": ("Caution", "A condition that needs the reader’s attention", "M11 4 3 19h18L13 4a1.13 1.13 0 0 0-2 0Zm1 6v4m0 2.5h.01"),
    "check": ("Confirmed", "A completed check, paired with a label", "m5 12 4 4L19 6"),
    "close": ("Close", "Dismiss an actual interface element", "m6 6 12 12M18 6 6 18"),
    "arrow-right": ("Next", "A link to the next step", "M4 12h15m-6-6 6 6-6 6"),
}


def glyph(d, color="currentColor"):
    return path(d, "none", stroke=color, stroke_width=1.75, stroke_linecap="round", stroke_linejoin="round")


symbols = []
for name, (title, desc, d) in GLYPHS.items():
    vector(f"assets/glyphs/{name}", 24, 24, title, desc, glyph(d))
    symbols.append(f'<symbol id="{name}" viewBox="0 0 24 24">{glyph(d)}</symbol>')
(BRAND / "assets/glyphs").mkdir(parents=True, exist_ok=True)
(BRAND / "assets/glyphs/sprite.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg">\n' + '\n'.join(symbols) + '\n</svg>\n')
(BRAND / "assets/glyphs/catalog.json").write_text(json.dumps(
    [{"id": key, "label": title, "usage": desc} for key, (title, desc, _) in GLYPHS.items()], indent=2, ensure_ascii=False) + "\n")

sheet = rect(0, 0, 1120, 510, BONE) + label(46, 52, "CUEHUSH  /  GLYPHS 01") + text(46, 115, "One stroke family.", 48)
for i, (name, (title, _, d)) in enumerate(GLYPHS.items()):
    col, row = i % 5, i // 5
    x, y = 46 + col * 208, 148 + row * 107
    sheet += (rect(x, y, 194, 93, WHITE, 10) + place(glyph(d, INK), x + 18, y + 15, 1.18) +
              text(x + 18, y + 70, title, 19))
vector("assets/glyphs/reference-sheet", 1120, 510, "Cuehush glyph reference", "Fourteen named line glyphs; see the guide for their usage.", sheet)

# Original fictional thumbnail. Only the face region changes between states.
def thumbnail(after=False):
    scene = (rect(0, 0, 640, 360, "#DCCFB0") + circle(170, 187, 170, "#E2A572") +
             path("M0 278Q119 228 202 261T410 249T640 247V360H0Z", "#ACC9BB") +
             path("M0 313Q134 267 217 308T408 292T640 298V360H0Z", "#84ABA0") +
             path("M0 337Q84 315 148 330T360 324T640 323V360H0Z", "#588579") +
             path("M35 360C44 282 86 263 125 253L202 253C246 263 291 292 300 360Z", "#355954") +
             path("M104 360 131 268H194L220 360Z", "#F4E2BE") +
             path("M121 228H202V265Q169 303 122 266Z", "#A95737") +
             path("M88 192C70 156 83 96 110 76C131 55 184 51 221 67C252 81 261 117 239 181L226 210L95 220Z", "#292A26") +
             path("M104 147C107 102 122 91 146 96C181 114 192 91 217 111C236 126 233 183 219 215C209 238 189 253 168 253C143 253 117 235 109 211C95 207 89 195 92 180C93 170 99 167 104 169Z", "#C67A53") +
             path("M107 150C110 119 119 104 133 101C143 115 180 116 217 110Q200 78 169 81Q112 78 103 128Z", "#292A26"))
    if after:
        scene += ('<defs><radialGradient id="soft-cheek"><stop stop-color="#D99368"/>'
                  '<stop offset="1" stop-color="#C67A53" stop-opacity="0"/></radialGradient>'
                  '<radialGradient id="soft-shadow"><stop stop-color="#975334" stop-opacity=".63"/>'
                  '<stop offset="1" stop-color="#975334" stop-opacity="0"/></radialGradient></defs>'
                  '<ellipse cx="165" cy="180" rx="60" ry="63" fill="url(#soft-cheek)"/>'
                  '<ellipse cx="162" cy="214" rx="42" ry="24" fill="url(#soft-shadow)"/>'
                  '<ellipse cx="168" cy="152" rx="53" ry="22" fill="url(#soft-shadow)"/>')
    else:
        scene += (path("M119 149Q134 138 148 145M180 143Q196 133 211 142", "none",
                       stroke="#403029", stroke_width=6, stroke_linecap="round") +
                  circle(136, 165, 5.3, "#282824") + circle(194, 160, 5.3, "#282824") +
                  path("M166 161Q154 185 167 186", "none", stroke="#955339", stroke_width=4, stroke_linecap="round") +
                  path("M145 204Q166 189 188 200Q191 219 169 226Q146 222 145 204Z", "#613A31") +
                  path("M148 202Q169 193 186 200L181 207Q165 211 148 202Z", "#F3D7BA"))
    scene += (circle(110, 207, 4, "#F7D58D") + rect(343, 68, 245, 190, "#F9E8C5", 4) +
              label(366, 109, "FIELD NOTES / 07", 15, "#594338") +
              text(365, 173, "DESK", 58, tracking=-2.4) + text(365, 229, "RESET", 58, tracking=-2.4) +
              rect(492, 307, 112, 28, INK, 5) + label(504, 326, "08:16", 13, BONE))
    return scene


vector("assets/demo/original", 640, 360, "Illustrated thumbnail, original", "A person beside the words Desk Reset; facial features are visible.", thumbnail(), png=True, opaque=True)
vector("assets/demo/softened", 640, 360, "Illustrated thumbnail, softened", "Same thumbnail, with softened features. The Desk Reset lettering and background stay visible.", thumbnail(True), png=True, opaque=True)


def diptych(x, y, size=1, fg=INK):
    return place(label(0, 0, "01 / ORIGINAL", 20, fg) + label(666, 0, "02 / FACE SOFTENED", 20, fg) +
                 place(thumbnail(), 0, 19) + place(thumbnail(True), 666, 19), x, y, size)


def bars(x, y, width, height, color, count=3):
    return "".join(rect(x + i * (width / (count * 4)), y + i * height * 1.95,
                        width * (1 - i / (count + 1.5)), height, color, height / 2) for i in range(count))


def swatches(x, y, pairs, step=166, sw=143, height=55, color=MOSS):
    out = ""
    for i, (name, hexval) in enumerate(pairs):
        dx = x + step * i
        out += rect(dx, y, sw, height, hexval, 4, stroke="#87948C", stroke_width=0.7)
        out += label(dx, y + height + 23, name, 11, color)
        out += label(dx, y + height + 42, hexval, 11, color)
    return out


# Three independent concept boards: one selected, two archived exploration routes.
board = (rect(0, 0, 1200, 740, BONE) + label(52, 59, "CUEHUSH STUDIO  /  ROUTE 01") +
         text(51, 136, "Soft Signal", 65, tracking=-2.3) +
         text(54, 178, "Keep the frame. Soften the cue.", 25, MOSS) +
         rect(54, 214, 405, 343, INK, 10) + place(mark(BONE, TEAL), 115, 252, 4.35) +
         label(82, 524, "01  /  THE REDUCTION MARK", 14, TEAL) +
         rect(479, 214, 668, 343, TEAL, 10) +
         place(thumbnail(True), 579, 234, .73) +
         rect(579, 503, 346, 31, INK, 4) + label(592, 524, "ILLUSTRATION / FACE REGION ONLY", 12, TEAL) +
         swatches(55, 597, [("INK", INK), ("BONE", BONE), ("MINT", TEAL), ("EMBER", ORANGE)], 168) +
         label(793, 626, "SELECTED DIRECTION", 17, ORANGE) +
         text(793, 660, "Warm, precise, quietly useful.", 22))
vector("assets/moodboards/01-soft-signal", 1200, 740, "Soft Signal mood board, selected",
       "Warm paper, dark green ink, mint, ember, crop corners and a thumbnail illustration with softened face features.", board, png=True, opaque=True)
board = (rect(0, 0, 1200, 740, "#EDEAE1") + label(52, 59, "CUEHUSH STUDIO  /  ROUTE 02", 14, "#453F37") +
         text(51, 136, "Quiet Index", 65, "#242321", tracking=-2.3) +
         text(54, 178, "A small field guide to a quieter feed.", 25, "#453F37") +
         rect(54, 214, 1092, 343, "#F9F8F2", 4, stroke="#453F37", stroke_width=1) +
         rect(54, 214, 1092, 42, "#242321", 3) + label(80, 241, "INDEX  /  01    02    03", 14, "#F9F8F2") +
         label(86, 301, "01 / A SELECTIVE EDIT", 15, "#46339A") +
         text(84, 376, "Leave the", 54, "#242321", tracking=-1.8) +
         text(84, 432, "picture intact.", 54, "#242321", tracking=-1.8) +
         path("M86 467H521M86 485H464M86 503H418", "none", stroke="#76726A", stroke_width=1.4) +
         place(thumbnail(True), 597, 270, .76) +
         swatches(55, 597, [("GRAPHITE", "#242321"), ("INDEX CARD", "#F9F8F2"), ("LAVENDER", "#DCD7F5"), ("IRIS", "#46339A")], 168) +
         label(793, 626, "EXPLORATION", 17, "#46339A") +
         text(793, 660, "Useful for dense documentation.", 22, "#242321"))
vector("assets/moodboards/02-quiet-index", 1200, 740, "Quiet Index mood board, alternate",
       "Field-guide concept with graphite, paper, lavender, and precise index rules.", board, png=True, opaque=True)
board = (rect(0, 0, 1200, 740, "#FAE9DE") + label(52, 59, "CUEHUSH STUDIO  /  ROUTE 03", 14, "#633F49") +
         text(51, 136, "Low Volume", 65, "#3A2437", tracking=-2.3) +
         text(54, 178, "A visual volume knob for reaction faces.", 25, "#633F49") +
         rect(54, 214, 1092, 343, "#3A2437", 14) +
         circle(855, 384, 144, "#D5A3A9") + circle(855, 384, 113, "#F4CBB6") +
         circle(855, 384, 77, "#FAE9DE") + circle(855, 384, 48, "#3A2437") +
         rect(853, 334, 8, 42, "#FAE9DE", 4) +
         bars(102, 270, 465, 13, "#D5A3A9", 4) +
         text(102, 444, "Turn it down.", 63, "#FAE9DE", tracking=-2.4) +
         label(105, 503, "TACTILE / DIRECT / ANALOG", 15, "#F4CBB6") +
         swatches(55, 597, [("PLUM", "#3A2437"), ("PORCELAIN", "#FAE9DE"), ("DUSTY ROSE", "#D5A3A9"), ("TERRACOTTA", "#90443B")], 168) +
         label(793, 626, "EXPLORATION", 17, "#90443B") +
         text(793, 660, "Friendly; can imply a volume control.", 22, "#3A2437"))
vector("assets/moodboards/03-low-volume", 1200, 740, "Low Volume mood board, alternate",
       "Analog volume metaphor in plum, porcelain and dusty rose.", board, png=True, opaque=True)

hero = (rect(0, 0, 1280, 740, INK) + lockup(51, 39, 1.04, True) +
        label(926, 75, "BRAND SYSTEM  /  01", 16, TEAL) +
        path("M58 120H1222", "none", stroke="#597876", stroke_width=1) +
        text(54, 242, "Turn down the faces.", 86, BONE, tracking=-3.3) +
        text(59, 294, "Face blur for YouTube thumbnails", 31, TEAL) +
        diptych(58, 359, .89, BONE) + label(58, 722, "ILLUSTRATION  /  SAME THUMBNAIL, SELECTIVE BLUR", 14, TEAL))
vector("assets/cuehush-overview", 1280, 740, "Cuehush brand overview",
       "Turn down the faces. Face blur for YouTube thumbnails. Two original thumbnail illustrations show the face-only change.", hero, png=True, opaque=True)

# Channel exports. The three listing concepts are intentionally NOT screenshots.
vector("assets/promo/store-small-440x280", 440, 280, "Cuehush small promo tile",
       "Cuehush. Turn down the faces. Face blur for thumbnails.",
       rect(0, 0, 440, 280, INK) + lockup(23, 19, .62, True) +
       place(mark(TEAL, TEAL), 333, 28, 1.31) + text(26, 144, "Turn down", 47, BONE, tracking=-1.8) +
       text(26, 194, "the faces.", 47, BONE, tracking=-1.8) +
       label(27, 240, "FACE BLUR FOR THUMBNAILS", 13, TEAL), png=True, opaque=True)
vector("assets/promo/store-marquee-1400x560", 1400, 560, "Cuehush marquee promo tile",
       "Cuehush. Turn down the faces. Face blur for YouTube thumbnails. Fictional example.",
       rect(0, 0, 1400, 560, INK) + lockup(56, 46, .95, True) +
       text(57, 233, "Turn down", 79, BONE, tracking=-2.7) +
       text(57, 321, "the faces.", 79, BONE, tracking=-2.7) +
       text(62, 392, "Face blur for YouTube thumbnails", 25, TEAL) +
       rect(666, 81, 676, 397, TEAL, 8) + place(thumbnail(True), 684, 100) +
       label(687, 509, "ILLUSTRATIVE THUMBNAIL", 14, TEAL), png=True, opaque=True)
vector("assets/promo/social-square-1080x1080", 1080, 1080, "Cuehush square social graphic",
       "Turn down the faces. Comparison of two fictional thumbnails.",
       rect(0, 0, 1080, 1080, BONE) + lockup(55, 42, 1.18) +
       label(770, 87, "A SMALL BROWSER TOOL", 15, MOSS) +
       text(54, 255, "Turn down", 115, tracking=-4.4) +
       text(54, 370, "the faces.", 115, tracking=-4.4) +
       text(59, 444, "Keep the thumbnail. Soften the face.", 38, MOSS) +
       diptych(58, 570, .737) + path("M59 922H1021", "none", stroke=MOSS, stroke_width=1) +
       label(59, 968, "ILLUSTRATED EXAMPLE", 17, MOSS) +
       text(58, 1024, "Face blur for YouTube thumbnails", 33), png=True, opaque=True)
vector("assets/promo/social-story-1080x1920", 1080, 1920, "Cuehush story graphic",
       "Turn down the faces. Portrait format with an illustrated before and after.",
       rect(0, 0, 1080, 1920, INK) + lockup(85, 193, 1.28, True) +
       text(86, 380, "Turn down the faces.", 88, BONE, tracking=-3.2) +
       text(89, 442, "Keep the thumbnail. Soften the face.", 38, TEAL) +
       label(90, 539, "01 / ORIGINAL", 19, TEAL) + place(thumbnail(), 90, 567, 1.40625) +
       label(90, 1135, "02 / FACE SOFTENED", 19, TEAL) + place(thumbnail(True), 90, 1163, 1.40625) +
       label(91, 1723, "ILLUSTRATION  /  FACE BLUR FOR YOUTUBE THUMBNAILS", 18, TEAL), png=True, opaque=True)
vector("assets/promo/repo-social-1280x640", 1280, 640, "Cuehush repository social card",
       "Cuehush. Face blur for YouTube thumbnails. Open source Chrome extension.",
       rect(0, 0, 1280, 640, BONE) + lockup(62, 50, 1.24) +
       text(59, 243, "Turn down", 91, tracking=-3.1) + text(59, 344, "the faces.", 91, tracking=-3.1) +
       text(64, 405, "Face blur for YouTube thumbnails", 28, MOSS) +
       label(64, 568, "OPEN SOURCE  /  CHROME EXTENSION", 16, ORANGE) +
       rect(606, 100, 612, 388, TEAL, 8) + place(thumbnail(True), 623, 124, .903) +
       label(623, 472, "ILLUSTRATED EXAMPLE", 14, INK), png=True, opaque=True)
for idx, (title, sub) in enumerate((
    ("The thumbnail stays.", "Detected face regions are softened while the rest of the image remains visible."),
    ("See the difference.", "Compare the original and softened state of the same thumbnail."),
    ("Detection runs in Chrome.", "The extension uses a bundled face detector in your browser."),
), 1):
    body = (rect(0, 0, 1280, 800, BONE) + lockup(54, 37, .9) +
            label(792, 80, f"LISTING STORYBOARD / 0{idx} / NOT A SCREENSHOT", 13, ORANGE) +
            text(54, 195, title, 71, tracking=-2.6) + text(58, 247, sub, 24, MOSS))
    if idx == 2:
        body += diptych(56, 342, .895) + label(57, 741, "REPLACE WITH ACTUAL BEFORE AND AFTER CAPTURE", 15)
    else:
        x = 493
        body += rect(56, 309, 404, 395, TEAL, 10) + place(mark(INK, ORANGE) if idx == 1 else glyph(GLYPHS["device"][2], INK),
                                                           135, 360, 3.6 if idx == 1 else 9.6)
        body += label(80, 668, "REPLACE WITH ACTUAL CAPTURE", 14, INK)
        body += place(thumbnail(True), x, 309, 1.142) + label(x, 749, "FICTIONAL THUMBNAIL / ART DIRECTION ONLY", 15)
    vector(f"assets/storyboards/{idx:02}-listing-concept-1280x800", 1280, 800, f"Listing storyboard {idx}, {title}",
           f"{sub} This is a concept, not a screenshot. Capture actual extension behavior for the store.", body, png=True, opaque=True)


def build():
    with tempfile.TemporaryDirectory(prefix="cuehush-") as tmp:
        cache = Path(tmp) / "swift-cache"
        swift_env = {**os.environ, "CLANG_MODULE_CACHE_PATH": str(cache)}
        outlined = subprocess.run(["swift", str(BRAND / "tools/outline.swift")],
                                  input=json.dumps(REQUESTS), text=True, capture_output=True, check=True,
                                  env=swift_env)
        outlines = json.loads(outlined.stdout)
        for filename, doc in VECTORS:
            filename.parent.mkdir(parents=True, exist_ok=True)
            filename.write_text(re.sub(r"@@(\d+)@@", lambda m: outlines[int(m.group(1))], doc))
        raster_jobs = []
        for entry in EXPORTS:
            src, dest, w, h, opaque = entry[:5]
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src is None:
                src = Path(tmp) / f"{dest.stem}.svg"
                src.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{entry[5]}</svg>')
            raster_jobs.append(dict(source=str(src), destination=str(dest), width=w, height=h, opaque=opaque))
        subprocess.run(["swift", str(BRAND / "tools/rasterize.swift")],
                       input=json.dumps(raster_jobs), text=True, check=True, env=swift_env)
    print(f"Wrote {len(VECTORS)} SVG masters and {len(EXPORTS)} PNG exports.")


if __name__ == "__main__":
    build()
