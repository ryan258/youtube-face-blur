# Competitive alternatives and name screening

Evidence reviewed 2026-11-12 (America/Chicago). English-language desk research. Store totals are rounded observations in the retrieved listings. Product features are documented or developer-reported unless source code is cited. No extensions were installed or run.

## Which alternatives solve the same job?

### Takeaway

FaceMask already occupies the selective thumbnail treatment niche. Whole-thumbnail swaps, whole-thumbnail covers, and recommendation controls solve adjacent versions of the browsing job. Cuehush can present a particular treatment (blur face regions, preserve the surrounding image) and make its local design inspectable.

### Cited Findings

| Alternative | Documented approach | Implication |
| --- | --- | --- |
| FaceMask for YouTube | Developer describes soft masking of detected human figures in thumbnails, customizable mask color and soft edges, and individual removal. Chrome Web Store showed v1.0.0, updated April 2, 2026, 10 users and no ratings. [Chrome Web Store listing](https://chromewebstore.google.com/detail/facemask-for-youtube/hiacpbikbbdckcdegnedkkchlndnmeeg) | Closest direct overlap. A face-region blur differs from its documented human-figure mask. Its stated per-thumbnail reveal and customization are UX advantages over the current Cuehush build. |
| Face Blur for Videos | Developer describes automatic face blur during YouTube playback, with blur, solid color and sticker options. The store listing acknowledges missed or lagging detections and slower playback on some machines. [Chrome Web Store listing](https://chromewebstore.google.com/detail/face-blur-for-videos/incekmibbobgmjippaidfkocjgefibgc) | Adjacent by name and technique. Lead with thumbnail previews to avoid confusion with playback effects. |
| DeArrow | Crowdsources descriptive titles and screenshot replacements, with a video-frame fallback if no submission exists. Store showed 100,000 users. [Product site](https://dearrow.ajay.app/) [Chrome Web Store listing](https://chromewebstore.google.com/detail/dearrow-better-titles-and/enamippconapkdmgfgjchkhakpfinmaj?hl=en) | A strong substitute for viewers bothered by both images and wording. Cuehush leaves titles and the source image's surrounding context in place. |
| Unclickbait | Developer describes a midpoint video-frame swap, uploader thumbnail fallback when a frame is unavailable, and a popup toggle. The site says it has no account, analytics or own servers and offers Chrome and Firefox. [Product site](https://unclickbait.app/) | A narrow substitute. Local processing and no account alone are weak differentiators in this category. |
| Swiyde | Developer describes a solid cover over every thumbnail and an individual reveal action. [Product site](https://swiyde.com/) | For users who want the entire image hidden. Cuehush serves those who want the surrounding image retained. |
| Unhook | Offers controls to hide the home feed, recommended sidebar, Shorts, comments and other sections. Store showed 1,000,000 users. [Chrome Web Store listing](https://chromewebstore.google.com/detail/unhook-remove-youtube-rec/khncfooichmfjbepaaaebmommgaepoid?hl=en-GB) | A broad substitute for people who want whole areas hidden. |
| Native YouTube controls | YouTube documents “Not interested,” channel feedback, and watch-history settings. With watch history turned off and no relevant history, home recommendations can disappear. [YouTube Help](https://support.google.com/youtube/answer/6342839?hl=en) [Watch history settings](https://support.google.com/youtube/answer/95725?hl=en) | No installation needed for users mainly interested in recommendation changes. |

- FaceMask's listing describes on-device masking and says it does not track, but the same listing declares user activity in its privacy section and the developer's privacy policy describes possible limited anonymous Google Analytics events. Treat these as conflicting public disclosures. The actual traffic was not inspected. [FaceMask listing](https://chromewebstore.google.com/detail/facemask-for-youtube/hiacpbikbbdckcdegnedkkchlndnmeeg) [Developer privacy policy](https://www.tedaitesnim.com/extensions/face-mask-for-youtube/privacy)
- DeArrow's maintainer committed a selector adjustment to restore title and thumbnail replacements after a YouTube change. This is a concrete precedent for the platform dependence of browser extensions that target the page's structure. [DeArrow commit](https://github.com/ajayyy/DeArrow/commit/efa73f536c5aa77df0805c9d426a42d0c31fe17f)
- Cuehush fetches source thumbnails, loads the bundled model via the Chrome runtime, and draws the blur over detected bounding regions. Its manifest loads the content script on YouTube and declares YouTube, ytimg and gstatic host access. [Local implementation](../../content.js#L305) [Detection and canvas pipeline](../../content.js#L390) [Model initialization](../../content.js#L657) [Manifest](../../manifest.json)

### Inferences

- Prefer a simple function statement: “Automatically blurs detected faces in YouTube thumbnails as you browse.” Pair it with a matched visual showing the same title, thumbnail and surrounding scene. Say the extension processes thumbnails in the browser, with an explanation of ordinary source image requests.
- “Detected faces” bounds the claim and protects against confusing this with guaranteed face suppression, identity concealment, or a blocker that identifies misleading content. An inspectable project and clear disclosures can make the privacy posture easier to evaluate. The evidence does not support first, only, most private, faster or more effective claims.
- Use the broader alternatives' store counts only to establish visible adoption for the category. The small direct rival's count and lack of ratings are insufficient to infer total demand, awareness or retention for face-specific tools.
- Maintenance risk extends to conflicts with other extensions that alter the same images. Verify compatibility only for combinations the project actually intends to support.

### Gaps

- No evidence of comparative accuracy, browser resource use, interaction effects, retention or accessibility outcomes.
- No independent confirmation of competing extensions' data practices beyond published claims and disclosures.
- No quantified market size, willingness to pay, or evidence for a medical or attention improvement claim.

## Do candidate names have obvious collisions?

### Takeaway

Retire Framehush. The narrower exact-phrase desk screen did not surface an apparent collision for Cuehush or fallback Thumbcalm.

### Cited Findings

- FrameHush already names an AI image and video generation platform with a product site and API branding. [FrameHush](https://www.framehush.com/)
- A secondary package index lists an exact-name Framehush Chrome extension for audio denoising. Its corresponding Chrome Web Store detail page could not be retrieved through the search tool, so current availability remains unconfirmed. The primary platform collision is sufficient reason to reject the name. [Socket package index](https://socket.dev/chrome/package/ejibffodibpcjnlefdbmbndgbpljdeln)
- Quoted web searches for “Cuehush” / “Cue Hush” and “Thumbcalm” / “Thumb Calm,” alone and combined with app, browser extension and YouTube terms, yielded no matches in the retrieved results. A separate indexed search scoped to Chrome Web Store, Firefox Add-ons and GitHub also yielded no Cuehush / Cue Hush hits. Search performed 2026-11-12.

### Inferences

- Cuehush works as a reversible working name. The initial descriptor should carry the function, since the name alone does not communicate thumbnail face blur.

### Gaps

- The screen did not establish availability across app stores, domains, handles, trademark records, unindexed listings or similar-sounding names. A search with no results is limited to the queries and index checked.
