# Thumbnail Face Blur

Thumbnail Face Blur is a desktop Chrome extension that automatically blurs detected faces in supported static thumbnails on `https://www.youtube.com/` after you enable it. You can still see the scene and read the video title. Face detection and blur run in your browser.

## Install in desktop Chrome

1. Use this project folder, or open [the GitHub repository](https://github.com/ryan258/youtube-face-blur), choose **Code → Download ZIP**, and unzip it. Keep `manifest.json`, the scripts, `models/`, and `brand/assets/icons/` in the same project folder.
2. Open `chrome://extensions/`, turn on **Developer mode**, then choose **Load unpacked** and select the folder containing `manifest.json`.
3. In the Chrome toolbar, open **Extensions → Thumbnail Face Blur**. Read the brief disclosure and choose **Enable face blur**. Chrome remembers this choice on this device.
4. Open YouTube at `https://www.youtube.com/` or refresh any YouTube tabs you already have open. Give thumbnails a moment to process.

**Pause or resume.** Turn the extension off or on in `chrome://extensions/` and refresh any open YouTube tabs.

**Updating an unpacked copy.** Choose **Reload** on its card in `chrome://extensions/`, then refresh any open YouTube tabs. If you unzipped the update into a different folder, remove the old entry and use **Load unpacked** with the new folder.

Some faces can go undetected, and YouTube layout changes can affect which images the extension reaches.

## How it works

The content script finds matching thumbnails and queues them as they approach the visible area, with a 250-pixel margin. It processes up to three thumbnail jobs at once per page by default. The bundled TinyFaceDetector model finds face regions, and the script blurs those regions in a canvas before displaying the result. The script watches for thumbnail changes as you scroll or move between YouTube pages.

The content script runs only on HTTPS pages at `www.youtube.com`. When it needs an original thumbnail, it requests the image over HTTPS from YouTube’s thumbnail CDN. These requests omit cookies and referrer information and reject redirects. The manifest uses no separate `host_permissions` entry. The only value saved to Chrome extension storage is your enable choice. Blurred results are cached temporarily in page memory. [Privacy policy](PRIVACY.md) · [Manifest](manifest.json) · [Content script](content.js)

## Troubleshooting

- **Faces still visible:** Open **Extensions → Thumbnail Face Blur** and check that face blur is enabled. Refresh your `www.youtube.com` tab and allow time for thumbnails to process. Check that the extension folder includes `face-api.min.js` and `models/`.
- **Browsing feels slow:** Close extra YouTube tabs or lower `MAX_CONCURRENT_PROCESSES` as described below. Each open YouTube page can run its own detection.
- **An entire page or thumbnail type stopped working:** Open the page’s Developer Tools console and check for thumbnail processing errors. A layout change can require updating `THUMBNAIL_SELECTOR` in `content.js`. If you report an issue, include the affected page type and any relevant error text, with private URLs or account details removed. [Report an issue](https://github.com/ryan258/youtube-face-blur/issues)

## Adjust the blur

Edit these settings near the top of [`content.js`](content.js), then use the extension's **Reload** button in `chrome://extensions/` and refresh YouTube.

| Setting | Default | Effect |
| --- | --- | --- |
| `BLUR_INTENSITY` | `"18px"` | Blur strength within each detected region. |
| `FACE_BLUR_PADDING` | `12` | Extra pixels around each detected face. |
| `MAX_CONCURRENT_PROCESSES` | `3` | Maximum thumbnail jobs at once per page. Try `2` or `1` if browsing slows down. |
| `FETCH_TIMEOUT` | `15000` | Maximum fetch time in milliseconds for a thumbnail source request. |
| `DEBOUNCE_DELAY` | `200` | Delay in milliseconds before rescanning after thumbnail changes. |

## Work on the project

[The manifest](manifest.json) configures the extension, [the content script](content.js) handles detection and blur, and `face-api.min.js` and `models/` supply the local detector. Start with [the development roadmap](ROADMAP.md) for known maintenance areas. To clone locally:

```sh
git clone https://github.com/ryan258/youtube-face-blur.git
```

Use the same unpacked installation steps to try a local edit. The extension loads from source. Node.js and `npm install` are for optional development tooling.

## Release resources

The [Chrome Web Store worksheet](brand/submission/listing.md) contains listing copy and submission materials. The [SWOT and market position](reports/Thumbnail%20extension%20market%20position.md) and [early brand exploration](brand/index.html) document the research and design history.

The extension source is available under the [MIT License](LICENSE). See the [third-party notices](THIRD-PARTY-NOTICES.md) for the bundled detector and its dependencies.
