# Chrome Web Store distribution

Sources checked November 12, 2026. Project observations refer to the current local worktree.

## What copy and visual assets fit the store?

### Takeaway

The extension package needs a 128 × 128 PNG icon, a concise manifest name and summary, and one to five genuine screenshots for the listing. The promotional tiles support discovery and both are optional under the current live guidance. [Manifest reference](https://developer.chrome.com/docs/extensions/reference/manifest) · [Supplying Images](https://developer.chrome.com/docs/webstore/images) · [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing)

### Cited findings

| Field | Format and status |
|---|---|
| Extension name | Manifest `name` is required and capped at 75 characters. It is used by the store and Chrome's install and management UI. [Manifest reference](https://developer.chrome.com/docs/extensions/reference/manifest) |
| Store summary | Manifest `description` is required by the store and capped at 132 characters. Plain text. [Manifest description](https://developer.chrome.com/docs/extensions/reference/manifest/description) · [Creating a great listing page](https://developer.chrome.com/docs/webstore/best-listing) |
| Detailed listing description | Enter the longer description in the dashboard. Start with a concise account of the core purpose and explain capabilities accurately. [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#product_details) · [Creating a great listing page](https://developer.chrome.com/docs/webstore/best-listing#item_description) |
| Store icon | Required 128 × 128 PNG in the ZIP and declared in the manifest. Aim for 96 × 96 artwork on transparent padding for a squarish design and check against light and dark backgrounds. Chrome also recommends a 48 × 48 icon for the extension manager and documents optional 16 × 16 for extension-page favicons. SVG and WebP are unsupported as manifest icons. [Supplying Images](https://developer.chrome.com/docs/webstore/images#extension_icon) · [Manifest icons](https://developer.chrome.com/docs/extensions/reference/manifest/icons) |
| Screenshots | At least one and at most five, full bleed and square corners. Prefer 1280 × 800. The image guide also allows 640 × 400. Show what the user will actually see. [Supplying Images](https://developer.chrome.com/docs/webstore/images#screenshots) · [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#graphic_assets) |
| Small promo tile | Optional 440 × 280 PNG or JPEG. Supports discovery. The image guide says items without one are shown after items that provide one. [Supplying Images](https://developer.chrome.com/docs/webstore/images#promotional_images) · [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#graphic_assets) |
| Marquee | Optional 1400 × 560 PNG or JPEG. Supply it for marquee eligibility. [Supplying Images](https://developer.chrome.com/docs/webstore/images#promotional_images) · [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#graphic_assets) |
| Promo video | Optional YouTube video link. [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#graphic_assets) |

- Google recommends visually clear promo artwork with minimal text and meaningful graphics at half size. Promotional tiles are global and screenshots and video can be localized. [Supplying Images](https://developer.chrome.com/docs/webstore/images#promotional_images) · [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#localize_your_listing)
- The current directly fetched image and dashboard pages both say the small tile is optional. An older cached version of the image page said it was required. The current canonical pages agree. [Supplying Images](https://developer.chrome.com/docs/webstore/images) · [Dashboard listing](https://developer.chrome.com/docs/webstore/cws-dashboard-listing#graphic_assets)
- The current worktree manifest has no `icons` entry. A public package needs the approved PNG icon declared there. [Project manifest](../../manifest.json) · [Manifest reference](https://developer.chrome.com/docs/extensions/reference/manifest)

### Inferences

- Export listing and promotional artwork as opaque 24-bit RGB PNG to avoid transparency surprises in the upload form. Keep the square store icon as an RGBA PNG with padding and retain editable masters separately.
- Use clearly labeled original concept imagery in the brand kit. For an actual store listing, capture the real enabled and disabled experience at 1280 × 800 using original or cleared thumbnail content. Ensure captions do not imply the extension provides a comparison widget or settings.
- Keep the detailed description concise. The short field limits are confirmed and the brand copy can fit comfortably without relying on a guessed long-field cap.

### Gaps

- The cited official public documentation does not state a numerical maximum for the detailed description or enumerate the screenshot color mode and alpha upload restrictions. Third-party reports differ on the long-description number. Verify exact dashboard validation if needed at submission, and use the dimensions and format above for export.

## How should the extension reference YouTube and Chrome?

### Takeaway

Use an independently named and drawn identity. Identify platform compatibility in plain text with attribution, and align all claims and imagery with the actual scope of the extension. [Chrome Web Store Branding Guidelines](https://developer.chrome.com/docs/webstore/branding) · [Google Brand Resource Center](https://about.google/brand-resource-center/guidance/) · [Program policies](https://developer.chrome.com/docs/webstore/program-policies/policies)

### Cited findings

- Google's general guidance reserves its marks from third-party names, logos, domains and slogans and bars visual imitation or implied endorsement. Chrome's store branding guide calls for a descriptive compatibility reference such as “for Google Chrome™” and attribution in the item description when Google marks appear in the title or description. Google's list includes YouTube™ and Google Chrome™. [General brand guidance](https://about.google/brand-resource-center/guidance/) · [Store branding](https://developer.chrome.com/docs/webstore/branding#describing-your-extension) · [Trademark list](https://about.google/brand-resource-center/trademark-list/)
- The Chrome badge can be used unmodified apart from resizing, with space from other marks, and must link to the extension's live store page. [Chrome Web Store badge guidance](https://developer.chrome.com/docs/webstore/branding#using_the_chrome_web_store_badge)
- Chrome prohibits deceptive listings and ads, misleading claims about store status or performance, false endorsement, keyword spam, and misleading installation calls to action. Store submission requires an accurate description, icon and screenshots. [Program policies](https://developer.chrome.com/docs/webstore/program-policies/policies) · [Troubleshooting violations](https://developer.chrome.com/docs/webstore/troubleshooting)
- The Store branding page permits standard unaltered screenshots of Google services for illustration and information. Google identifies creator-submitted YouTube assets as separate third-party content whose rights it cannot clear. [Store branding](https://developer.chrome.com/docs/webstore/branding#using-screenshots) · [Brand Resource Center](https://about.google/brand-resource-center/guidance/)

### Inferences

- Use the chosen independent product name in the manifest and store title. Put a factual compatibility line in the description, such as “A thumbnail face blur extension for Google Chrome™. Works with thumbnails on YouTube™.” Add attribution following Google's model, for example “YouTube and Google Chrome are trademarks of Google LLC. Use of these trademarks is subject to Google Permissions.”
- Lead with face detection on video thumbnails as users browse. Describe it as best effort and keep claims about privacy, accessibility, and performance narrow. Omit a store badge until the item is available and links to the actual listing.
- Use a literal repository CTA for a repository handoff. If a later CTA starts a store install flow, make the install action explicit in its label and destination.

### Gaps

- Store approval, brand permission, and third-party image rights are decisions for the specific materials and account. These policy lookups do not establish any approval.

## What privacy and permissions evidence matters?

### Takeaway

The current architecture supports a precise on-device claim. The extension reads thumbnail source URLs, may fetch the source images, and processes those images using its bundled model in the browser. Store privacy paperwork and permissions still require a review tied to the version being submitted. [Project manifest](../../manifest.json) · [Content script](../../content.js) · [Chrome privacy FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)

### Cited findings

- The manifest injects a bundled face-api library and content script on YouTube pages. It declares `*.youtube.com`, `*.ytimg.com` and `*.gstatic.com` over the wildcard scheme. It includes no separate extension popup, options page, or background worker. [Project manifest](../../manifest.json)
- The script chooses source URLs from matched thumbnail elements, can issue a `fetch()` to the URL selected from the page, uses the image in a canvas and encodes the modified image as a data URL, and caches successful results by source in a bounded in-memory map. Model assets load from `chrome.runtime.getURL("models")`. Diagnostic warnings can include source URLs. No developer upload or analytics endpoint is apparent in the application content script. These are observations from source, not a network trace of the packaged extension or a full audit of the vendored library. [Content script](../../content.js)
- Content-script fetches are made in the page's web origin context and remain subject to cross-origin rules even if the extension has host permissions. This differs from requests from an extension service worker or foreground extension page. [Cross-origin network requests](https://developer.chrome.com/docs/extensions/develop/concepts/network-requests)
- Chrome requires a narrowly defined single purpose, permission justifications for permissions used, and minimal scope. The dashboard expects disclosures and Limited Use certification. The program policy limits user-data handling to the disclosed purpose and requires an accessible privacy-policy link when the extension handles user data. The FAQ specifically includes website resources among examples of user data and requires disclosure for local handling as well. [Dashboard privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy) · [Program policies](https://developer.chrome.com/docs/webstore/program-policies/policies#protecting_user_privacy) · [Privacy FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)
- The disclosure policy calls for prominent disclosure and informed consent where user data is handled. The FAQ specifies an in-product flow before handling data when prominent disclosure applies, and says store description alone does not satisfy that requirement. The FAQ also calls for a Limited Use statement on the project homepage or one click from it when requesting user data. [Disclosure policy](https://developer.chrome.com/docs/webstore/program-policies/disclosure-requirements) · [Privacy FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)

### Inferences

- Privacy copy should explain the source image request, local face detection and blur, and temporary working data, including the source URL and generated image cache. “Face detection and blur happen in your browser” is supported. “No network requests,” “nothing leaves your computer,” and “no data is handled” conflict with or exceed the evidence. A narrow “no cloud face-detection service” claim fits the reviewed application source.
- For submission, check actual request destinations and package behavior, remove any unneeded declared scope, and justify each remaining scope against the user-facing purpose. No hard-coded `gstatic.com` endpoint appears in the app script, but it uses DOM-supplied thumbnail URLs. `ytimg.com` and `gstatic.com` host permissions do not make content-script fetches bypass CORS, so test the real need for both rather than guessing.
- Treat thumbnail resources as within the privacy disclosure review because the script directly accesses and uses website content. Document the user-facing purpose and actual data handling, provide a public privacy policy and accurate dashboard disclosures if submitting, and check the store's consent requirement for this exact flow before release. The current manifest has no dedicated disclosure UI. Bundled code and fetched image data are distinct for the dashboard's remote-code declaration.
- Approval is a practical distribution dependency. Google says review may vary and previously approved items can be reviewed again. A finished asset kit does not predict approval. [Chrome Web Store review process](https://developer.chrome.com/docs/webstore/review-process)

### Gaps

- The current worktree contains no package-level network trace, confirmation of which host grants are necessary, final Dashboard disclosures, or store reviewer outcome. The precise treatment of local processing and source image requests in dashboard collection checkboxes and consent UI should follow the final implementation and current store guidance.
