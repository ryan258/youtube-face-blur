# Thumbnail Face Blur privacy policy

Applies to Thumbnail Face Blur 1.0. Prepared November 12, 2026.

Thumbnail Face Blur blurs detected faces in supported static video thumbnails on desktop YouTube. Ryan Johnson maintains Thumbnail Face Blur. The extension works in Chrome without a Thumbnail Face Blur account.

## What Thumbnail Face Blur handles

- **Enable setting.** The Thumbnail Face Blur toolbar menu explains what the extension handles and asks you to choose **Enable face blur**. Thumbnail Face Blur stores that choice as a single on/off value in Chrome's local extension storage. It does not sync the setting to a Thumbnail Face Blur service.
- **Thumbnail image addresses and pixels.** Once enabled, Thumbnail Face Blur reads the image addresses of supported thumbnail elements on `https://www.youtube.com/`. As thumbnails approach the visible part of the page, Thumbnail Face Blur may request the original image from a YouTube thumbnail server over HTTPS. The request uses the image address and omits cookies, authentication credentials, and referrer information. The server receives the image request and normal connection information, such as the IP address. Those services are governed by [Google's privacy policy](https://policies.google.com/privacy).
- **Local face detection and blur.** The model ships with the extension. Chrome uses it on your device to locate possible faces and blur those regions. Thumbnail Face Blur does not identify people or send image pixels, face locations, or blurred results to the maintainer or a detection service.
- **Temporary processing.** Thumbnail Face Blur keeps source addresses and processed results in memory or in the current YouTube page while it runs. It does not create a persistent history of thumbnails, pages visited, or videos watched. Chrome may independently cache image responses. If an image fails to load or process, a diagnostic with its address may appear in the local Chrome developer console.

Thumbnail Face Blur has no analytics, advertising, tracking, or developer data collection endpoint. The maintainer does not receive browsing information from the extension. Thumbnail Face Blur uses website content and thumbnail URLs only to provide face blur. Its use of data complies with the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/policies#protecting-user-privacy), including the [Limited Use requirements](https://developer.chrome.com/docs/webstore/program-policies/limited-use).

## Controls and contact

To stop thumbnail processing, disable Thumbnail Face Blur at `chrome://extensions/` and refresh any open YouTube tabs. Removing the extension clears its stored enable setting. Closing or reloading a tab clears the extension's temporary processing state for that page.

For privacy questions, contact the maintainer through the [Thumbnail Face Blur issue tracker](https://github.com/ryan258/youtube-face-blur/issues). Issues are public. Leave out private image URLs, account information, and browsing history.
