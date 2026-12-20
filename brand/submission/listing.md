# Thumbnail Face Blur Chrome Web Store listing and dashboard worksheet

Use this worksheet for the first Thumbnail Face Blur submission. Copy the text blocks into the matching fields after the owner confirms the final package, screenshot rights, and disclosures.

## Store listing

### Name from the manifest

```text
Thumbnail Face Blur
```

### Summary from the manifest

```text
Automatic face blur for YouTube™ thumbnails, for use with Google Chrome™. Processing runs in your browser.
```

The name is 19 characters and the summary is 106. Chrome's manifest limits are 75 and 132, respectively. [Manifest name](https://developer.chrome.com/docs/extensions/reference/manifest/name) · [Manifest description](https://developer.chrome.com/docs/extensions/reference/manifest/description)

### Detailed description

```text
Thumbnail Face Blur automatically blurs detected faces in supported static thumbnails as you browse YouTube™. Keep the surrounding preview and video title visible so you can still see what the video is about.

This extension is designed for Google Chrome™ on desktop. Open Thumbnail Face Blur from Chrome’s Extensions menu, read what the extension uses, and choose Enable face blur. Open or refresh a YouTube page. The extension uses a bundled face detector and applies the blur in your browser. You can pause it from Chrome’s extensions page and refresh YouTube.

The extension reads thumbnail image addresses from the YouTube page and may request the original images from YouTube’s image host over HTTPS. Face detection and blur run in Chrome. The extension saves only your enable choice in its settings.

The detector may miss a face or blur a nearby region by mistake. The original thumbnail can appear while a preview loads or when its layout is unsupported. The blur applies to thumbnail images. Video playback works as usual.

This is an independent extension. Use the support link to report an affected layout, a missed face, or a performance problem.

YouTube and Google Chrome are trademarks of Google LLC. Use of these trademarks is subject to Google Permissions.
```

### Other listing fields

| Field | Value or owner decision |
| --- | --- |
| Primary category | **Social Media & Networking** is the recommended fit for a change to the YouTube browsing experience. |
| Language | **English** |
| Homepage URL | `https://github.com/ryan258/youtube-face-blur`. Confirm the Thumbnail Face Blur README and its privacy link are publicly visible before use. |
| Support URL | `https://github.com/ryan258/youtube-face-blur/issues`. This is the public issue tracker. Direct users to the policy contact for private matters. |
| Official URL | Optional. Choose an owner-verified site in the dashboard only if one has been set up for Thumbnail Face Blur. |
| Mature content | Owner confirms against the package and final assets. The extension filters previews on the site and supplies no editorial catalog of its own. |
| Promotional video | Optional. Leave blank for this asset set. |

[Store listing fields](https://developer.chrome.com/docs/webstore/cws-dashboard-listing) · [Category definitions](https://developer.chrome.com/docs/webstore/best-practices#choose-your-extensions-category-well) · [Google trademark guidance](https://developer.chrome.com/docs/webstore/branding) · [Project issue tracker](https://github.com/ryan258/youtube-face-blur/issues)

## Graphics

| Upload | File and copy |
| --- | --- |
| Required icon | [128 × 128 PNG](../assets/icons/icon-128.png). Confirm that the package declares it. |
| Screenshot 1 | [Before and after face blur, 1280 × 800 PNG](screenshots/01-face-blur-before-after-1280x800.png). This comparison uses matched crops from real browser captures. |
| Caption | Original and blurred views of the same video thumbnail. Thumbnail Face Blur softens the detected face while keeping the rest of the preview visible. |
| Alt text | Two crops of the same Sintel video thumbnail on YouTube. Sintel’s face and the dragon’s snout appear on the left. On the right, the face is blurred and the snout remains visible. |
| Embedded credit | Sintel artwork © Blender Foundation \| durian.blender.org · CC BY 3.0 · Cropped; face blurred on right. |
| Optional small tile | [440 × 280 PNG](screenshots/store-small-440x280.png). Original promotional artwork. |
| Optional marquee and video | Leave blank for this submission. |

Use the comparison above for the screenshot field. The [rights and capture record](SCREENSHOT-RIGHTS.md) identifies the artwork, crop, license, and credit. Retain the embedded credit. [Chrome image guidance](https://developer.chrome.com/docs/webstore/images) · [Sintel project](https://durian.blender.org/) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

## Privacy practices

### Single purpose

```text
Automatically blur detected faces in supported static YouTube thumbnails displayed in desktop Chrome.
```

### Permissions justification

The Thumbnail Face Blur 1.0 submission manifest is scoped to `https://www.youtube.com/*` for content-script injection and access to bundled model resources. It uses no separate `host_permissions` field. Verify those values in the exact ZIP and enter the explanation below if the dashboard asks why Thumbnail Face Blur runs on those pages.

```text
Thumbnail Face Blur runs on HTTPS pages at www.youtube.com to locate supported static thumbnails, read their source URLs, and display the locally blurred result in the existing image element. The bundled detector and model resources are available on those pages for local face detection after opt-in.
```

Thumbnail image requests originate in the YouTube page context and follow the browser’s cross-origin rules. The loader allows HTTPS GET requests to `i.ytimg.com` and its `i1` through `i4` aliases. Requests omit credentials and referrer, and reject redirects. [Permissions fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy#list_and_justify_any_permissions) · [Content-script network requests](https://developer.chrome.com/docs/extensions/develop/concepts/network-requests)

If the dashboard asks about the `storage` permission, use this text.

```text
Thumbnail Face Blur uses Chrome local storage to remember the user’s choice to enable face blur. The popup saves a single on/off setting after the user chooses Enable face blur. Thumbnail images and source URLs are not written to extension storage.
```

### Remote code

Expected answer for a package with the reviewed architecture is **No, I am not using remote code**. Confirm the exact ZIP bundles the content script, face detection library and model. An original thumbnail response is image data. The extension processes it locally. [Remote-code field](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy#declare_any_remote_code)

### Data usage and policy

| Dashboard field | Evidence and action |
| --- | --- |
| Data types | Review **Website content** first. After the user enables face blur, Thumbnail Face Blur reads thumbnail image URLs from page elements, may retrieve the source images over HTTPS in the YouTube page context, and processes the images in Chrome. It temporarily keeps source URLs, status, and some processed previews in page state or memory. Source URLs can appear in diagnostic console output. Chrome local extension storage holds only the enable choice. The reviewed design has no product account, analytics endpoint, or cloud face processing. Verify how the dashboard classifies transient local processing and these source-image requests. Confirm any checkbox selection against the exact package and live form. |
| Other data types | Source inspection shows image detection and browser-local processing. It does not establish browsing-history collection, activity tracking, or face identification. Do not infer collection of those categories from image access alone. Review release behavior and the dashboard’s definitions. |
| Limited Use certification | Owner reviews and attests to the displayed statements for the final package. Check sale, transfer and unrelated use against actual behavior and disclosures before certifying. |
| Policy URL | Source is [PRIVACY.md](../../PRIVACY.md). Candidate public URL is `https://github.com/ryan258/youtube-face-blur/blob/main/PRIVACY.md`. This URL returned 404 in the preflight. Publish the reviewed policy, then confirm that the URL works while signed out before using it. |
| Prominent disclosure and consent | The extension starts with face blur off. Its popup states what thumbnail data is used and asks the user to choose **Enable face blur** before processing starts. Fresh-profile testing found no model or thumbnail requests initiated by the extension before opt-in. The owner reviews the disclosure and verifies the public policy link before attesting. |

[Privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy) · [Disclosure requirements](https://developer.chrome.com/docs/webstore/program-policies/disclosure-requirements) · [User Data FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)

## Reviewer instructions

Use this if the dashboard requests reviewer instructions. The release build blurred the Sintel thumbnail in the linked playlist while signed out.

```text
Open Thumbnail Face Blur from the desktop Chrome Extensions menu. Read the disclosure and choose Enable face blur. Open or refresh the Official Blender Open Movies playlist at https://www.youtube.com/playlist?list=PL6B3937A5D230E335 and look for the Sintel row. The detected face is blurred while the rest of the thumbnail and its title stay visible. YouTube can reorder content or change layouts, so the exact position of the row may vary.

To compare, disable Thumbnail Face Blur in Chrome’s extension manager and refresh the page.
```

## Owner sign-off

- Confirm the publisher name, public contact and any account declarations requested by the dashboard. Choose visibility, countries or regions, and the timing of publication. These depend on the owner’s intended distribution.
- Confirm the exact ZIP matches the listing, starts and stops as described, and has the minimum permissions. Confirm network and data behavior before making the privacy declarations.
- Confirm the privacy URL and public homepage work while signed out, and the selected screenshot permissions and credits are recorded.
- Review the live dashboard validation and preview before submitting. Store review and publication are separate from this handoff.

[Distribution settings](https://developer.chrome.com/docs/webstore/cws-dashboard-distribution) · [Chrome Web Store review process](https://developer.chrome.com/docs/webstore/review-process)
