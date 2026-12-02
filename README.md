# MBH Home Improvements — redesign proposal

[![MBH social preview: a blueprint section of a Brooklyn row house draws itself, the boiler fires, heat rises to the radiators, water runs to the kitchen and bath, a split unit starts blowing, and the mobile tab bar rises in](og/og-preview.gif)](og/og-video.mp4)

<sub>Social preview video, 1200×630 at 60 fps. Click for the full-quality mp4.</sub>

**Live:** https://mbh-improvements.vercel.app/

A single-file concept homepage for **mbhimprovements.com**, the website of MBH Home Improvements, a plumbing, steam heating, split unit, controls and remodeling contractor at 1245 59th Street in Boro Park, Brooklyn (office 718-713-2050, direct 347-546-8401). Replaces the current Incomedia WebSite X5 site.

## Concept

**Drawn by an engineer. Built by a mechanic.** The owner trained as an electrician, an aviation mechanic and an electro-mechanical engineer, ran an industrial contracting company, and still reads and draws blueprints in AutoCAD and SketchUp. So the site is a set of engineering drawings.

- **Hero:** a blueprint section of a Brooklyn row house, cellar to cornice, with a real title block (*MBH Home Improvements Corp. · 1245 59th St · Sheet M-1*). On load the linework draws itself, then the steam boiler fires and heat climbs the riser into the radiators, water runs up to the kitchen and bath, and the split unit starts blowing. Three status pills (Heat · Water · Air) switch on with it. Six numbered callout balloons mark the boiler, water lines, split unit, seltzer line, stairs and new partition, and the title block.
- **Proof band** is a dimension line: years in Brooklyn (computed), engineer-trained, Mirage® 5-year compressor warranty, free estimates in Boro Park, office hours.
- **On the job:** twelve of MBH's own job photos (water meter, boiler room, control board, seltzer taps, copper lines, tile, red oak shelves, iron railing, skylight) as numbered drawing sheets M-02 to M-13.
- **"What needs fixing?"** tabs, numbered to match the hero callouts: No heat · A leak or new line · Window unit to split · A machine or control · A remodel · Plans first. Hero chips jump to the matching tab; each tab's CTA preselects the form.
- **Trade the window unit for a split (set piece, near the end):** an elevation drawing of a brick wall. It plays through once when scrolled into view: window unit → out it comes → Mirage split installed, with the indoor unit drawn as a hidden (dashed) line, the outdoor unit on its bracket and a red dimension line, *About 10 ft*. The offer grid carries the real numbers ($800 12,000 BTU unit, supply only; 110 V or 220 V; 5-year compressor warranty; installing since 2015).
- **About** as a logbook from 1992 to today, with the T-28 Trojan restoration photo and the site's own business creed.

**Page order:** hero → dimension proof band → on the job → services tabs → split set piece → about → customers → FAQ → contact & estimate form.

**Carried over from the live brand:** the "MBH / Improvements" wordmark lockup in Patua One (the live site's display face), rebuilt as one `currentColor` vector path from the font; the navy `#253a58` (now the blueprint navy) and the red `#c02b2f`/`#992126` (callouts, CTAs, the tab-bar mark); the site's own lines ("We take your ideas and … turn them into reality, providing solutions based on your needs", "Ask for advice", the business concept quote).

**Type:** Patua One (display, carried over, used only at 28px and up), Zilla Slab SemiBold + Italic (card headings and accent words; sturdy slab that pairs with Patua), Public Sans (body; replaces Questrial, whose light geometric strokes thin out at text sizes), IBM Plex Mono (drawing annotations and labels).

## Audit summary (live site, December 2026)

1. **No phone number is tappable on the homepage, and the numbers disagree.** Zero `tel:` or `mailto:` links on the homepage. The office number is 718-713-2050, the "direct" number is written "347-5468401", and the Contact page's CALL NOW button dials the 347 number while the 718 number is printed above it. → Both numbers as `tel:` links everywhere, a Call sheet in the mobile tab bar listing both.
2. **Typos in the headlines and the trust copy.** The homepage's main heading reads "Improvemens and Repairs"; "Satisfied costumers", "staten isaland", "Foucets", "Our Best Offert", "silicen", "Reserved Rigths", "MBH Home immprovements Corp."; the Split Units page opens with "The Nes is here, arriving to Bropark… The Heimishe installation… whatever that means." → All copy rewritten in plain American English, keeping the facts.
3. **The business has four names.** The title tag says "MBH Mechanical", the header "MBH Improvements", the History page "MBH Home Improvement Corp.", the footer "MBH Home immprovements Corp."; the footer also lists three domains (MBHimprovements.com, IamYourplumber.com, Handy-Man.online) and two emails (Outlook and the domain). → One name, one domain, one email. **Confirm the legal name.**
4. **Junk text on every page.** The Google Analytics ID "G-QE66X4CXNR" prints as visible text in the top-left corner; the homepage carries two stray links to a Spanish unit-converter site (convertlive.com). → Removed.
5. **Search and share metadata.** Titles are "MBH Mechanical", "SplitUnit - MBH Mechanical"; inner pages have no meta description; `og:title` is "Home Page"; `og:image` is a 108×104 favicon over `http://`; `og:url` uses `http://www.MBHimprovements.com` with capitals; no structured data. → New title/description, OG image + video, `HomeAndConstructionBusiness`/`Plumber`/`HVACBusiness` + `FAQPage` JSON-LD.
6. **Accessibility.** Every content image has empty alt text; the only real heading on each page is the H1 site name (every section title is styled text); the gallery is a carousel with unlabeled dot buttons; footer text sits over a busy photo; "To use this website you must enable JavaScript." → axe-core: **0 violations** (WCAG 2.2 AA + best practice) at 1440 and 390px.
7. **The best content is buried.** Real job photos (boiler room, control boards, copper, tile, woodwork) sit in a History-page carousel while the homepage uses stock; free estimates in Boro Park, office hours, the Mirage warranty and the $800 unit price live only on inner pages; "Interior Remodeling → MORE" links to the History page. → All on the homepage.
8. **Dead social links.** Facebook goes to facebook.com and YouTube to youtube.com/user. → Removed; only the X handle @MBHMechanic is kept (**confirm it's active**).
9. **Contact form** relies on a "Check word" captcha and JavaScript-only fields, with no confirmation of what happens next. → Short estimate request (name, phone, neighborhood, job type chips, details) with a clear promise ("We'll call you back during office hours").
10. **Privacy (discuss privately, not in outreach):** customer photos are published with full names in the filenames, alongside named testimonials. → The redesign uses no customer photos or names; quotes are attributed by neighborhood.

## What's in the redesign

- Utility strip (labeled `aside`) with hours and both phone numbers; sticky header with the wordmark, nav and an estimate button; working mobile menu (`aria-expanded`, focus to first link, Escape returns focus).
- Hero scene: one deterministic `Scene.apply(t)` shared with the OG video; `<svg role="img">` with a title and full description; status pills are `aria-live` with visually hidden on/off text.
- Services tabs (`role=tablist`, arrow/Home/End keys, `aria-selected`, `hidden` panels, `aria-orientation` switches to horizontal when the tabs become a swipe row at ≤980px). The panel area reserves the tallest panel's height.
- Split stepper (`aria-pressed` buttons, `aria-live` readout with reserved height); the swap plays once on scroll, never under reduced motion (it jumps to the installed state).
- FAQ (7 `<details>`, mirrored exactly in `FAQPage` JSON-LD), contact card, estimate form with a demo submit handler.
- **Mobile tab bar** (≤980px): MBH mark · Fix · Split · Call (sheet with both numbers) · **Get an Estimate** pill ("Estimate" under 430px). Scroll-spy marks Fix and Split. It rises after the hero's systems come online, stays visible through the footer, and the footer is padded so it's never covered.

## Spacing, type & performance

- Spacing tokens 8/12/16/24/32/48/64px, fluid section padding `clamp(64px,9vw,112px)`; `--lh-body:1.65`, `--lh-tight:1.06`, `--track-label:.12em`; 16px body on phones, 13px eyebrows, 12px micro-labels.
- Color: red `#c02b2f` is a fill (white text on it); red text uses `#a3242a`; muted text `#4b5563` passes 4.5:1 on the darkest paper; gold `#ffd27a` labels and focus rings on navy.
- One `backdrop-filter` (sticky header), one rAF-throttled scroll handler (reveals, scroll-spy, split play, hero visibility), the hero's rAF loop stops when the hero is off screen, pre-tinted SVG grain, no blend modes, lazy-loaded photos.
- Load sequence: header slides down → headline lines rise from padded masks → lede, CTAs, chips → plate springs in → linework draws, boiler fires, water and air follow, callouts pop → tab bar rises. Gated on `load` + `document.fonts.ready` + 250ms with a 4s fallback; reduced motion shows the finished drawing; without JS everything is visible.
- Phones: the hero text column uses `display:contents` so the drawing lands right after the lede; hero CTAs give way to the tab bar; chips, tabs, job photos and quotes are snap-scrolling swipe rows; first/last fields pair up.
- Verified at 1440, 390 and 360px: no horizontal overflow, no console errors, axe 0 violations, tab bar visible at hero/mid-page/footer with and without reduced motion and hidden on desktop, exactly one tab-bar item selected in Fix and Split and none elsewhere, tab keys, menu and call-sheet Escape behavior, stable panel and readout heights.

## Notes before launch

- **Logo:** rebuilt from Patua One to match the live header text; replace `<symbol id="brand-logo">` / `brand-mono` with a master vector if MBH has one, and regenerate the icons.
- **Photos** are hotlinked from mbhimprovements.com for this proposal. At launch, move them to the new host and confirm MBH owns them. No customer photos are used.
- **No invented claims.** Every service, price, warranty, date, credential, neighborhood and quote comes from the live Home, More Services, Split Units, History and Contact pages. Customer quotes are lightly edited for grammar and attributed by neighborhood only. The drawing is an illustration, not a real job.
- **Confirm before launch:** legal business name; whether "Ariel" is the right contact name for the email; the $800 unit price and stock; ZIP code for the address; the X account; whether "since 2015" should read as years in business.
- **Form:** demo submit handler. Wire it to the office inbox (Formspree or a serverless function).

## Files

- `index.html` — the page (inline CSS/JS; Google Fonts is the only external request besides the hotlinked photos)
- `logo.svg`, `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest`
- `og/og-video.html` — 1200×630 composition driven by a deterministic `render(t)`; `og/og-video.mp4` (8 s, 60 fps H.264); `og/og-image.jpg` (final frame); `og/og-preview.gif`
- `build/` — `logo.py` (wordmark paths from Patua One), `scene.js` + `scene.css` (hero drawing), `elev.svg`, `template.html` + `build.py` (→ `index.html`), `icons.py`, `og_build.py` + `render.py`, `harness.py`, `tests.py`, `behave.py`, `axe.py`

## Social preview & metadata

Beats: the logo and "Drawn by an / engineer. / Built by a / *mechanic.*" rise while the section drawing draws itself → the boiler fires, heat climbs to the radiators, water runs up the riser, the split unit blows, the six callouts pop → the mobile tab bar rises last, then holds. A phone/services ticker moves exactly 1px per frame (verified on the encoded file).

`og:url`, the canonical, OG/Twitter images, the video and JSON-LD all point at the deploy URL, **https://mbh-improvements.vercel.app/**. At launch, find-and-replace that URL with `https://www.mbhimprovements.com/`.
