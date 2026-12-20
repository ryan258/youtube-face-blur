# Thumbnail Face Blur 1.0 · Chrome Web Store review

Start with the [final listing and dashboard worksheet](listing.md). It contains the text to paste, the proposed category, the permission and data disclosures, and the reviewer steps. Use the [live before-and-after image](screenshots/01-face-blur-before-after-1280x800.png), the [optional small promo tile](screenshots/store-small-440x280.png), and the [128 px crop-mark icon](../assets/icons/icon-128.png). The [screenshot rights record](SCREENSHOT-RIGHTS.md) documents the Blender Foundation artwork and its attribution.

## What passed

- The extension ZIP has `manifest.json` at its root, the declared icons and scripts, the packaged detector and its two model files, and the license notices. The review copy includes the ZIP and its SHA-256 checksum.
- Chrome 157.0.8103.51 on macOS loaded the extracted release build as **Thumbnail Face Blur** with the crop-mark icon. A fresh signed-out profile showed no extension-initiated thumbnail or model requests before opt-in. The focused **Enable face blur** button accepted the Space key. The packaged extension then blurred the same *Sintel* thumbnail on both live search results and the official playlist. The final package preserves the tested executable files and manifest byte for byte.
- After opt-in, the extension's observed remote requests were HTTPS GETs to `i.ytimg.com`. The browser reported no Cookie, Authorization, or Referer header values in those requests. The code also explicitly omits credentials and referrer and rejects redirects. The detector script and model loaded from the extension origin.
- Seven targeted content checks passed, including the HTTPS thumbnail allowlist and stale-image handling. These checks cover the tested desktop views. Detector misses and false positives remain possible.

## Before uploading

1. Review the [privacy policy](../../PRIVACY.md), publish it at the URL in the worksheet, and confirm that URL works while signed out. It currently returns 404. Chrome requires a public policy link for extensions that handle user data.
2. In the developer dashboard, confirm the publisher contact and distribution settings, enter the reviewed declarations, and check the listing preview. Version 1.0 assumes a first upload. For an existing dashboard item, compare against its current package version first.

The upload file is the inner `Thumbnail-Face-Blur-1.0.zip`. The review packet keeps that package separate from the listing graphics and owner documents. [Chrome packaging](https://developer.chrome.com/docs/webstore/prepare) · [Privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy)
