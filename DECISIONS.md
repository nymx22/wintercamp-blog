# Decisions log

Every decision about the workshop, with the reason. Newest at the bottom. When you change a decision later, add a new entry that points to the old one. Don't delete the old one.

| # | Date | Decision | Why |
|---|---|---|---|
| D1 | 2026-12-21 | **Platform: Blogger (blogspot)**, not Neocities | The flyer already says Blogger, and posting is built in, so people are more likely to keep writing. |
| D2 | 2026-12-21 | ~~We write our own starter theme from scratch.~~ **Replaced by D9.** We don't modify Simple or Contempo. | It has to be short and readable for beginners, and it lets the three layers work on Blogger. |
| D3 | 2026-12-21 | Layers on Blogger: ① variables/pickers at the top of the theme → ② a marked "your CSS" spot / Add CSS → ③ structure in safe places: post HTML (voices, hidden text), sidebar gadgets, drag-and-drop Layout page. **No template surgery for beginners.** | Blogger's full template XML is where beginners break things. |
| D4 | 2026-12-21 | **Neocities dropped from the day.** It gets one slide plus a homework note. No Neocities files. | Two platforms would double the prep and confuse beginners. |
| D5 | 2026-12-21 | Facilitator makes a throwaway test blog. Claude drives Chrome to test everything and take all screenshots. | Several Blogger behaviours are only confirmed by community posts, not official docs (see F-list). |
| D6 | 2026-12-21 | Keep this repo improvable: `PLAN.md` (spec, versioned) + `DECISIONS.md` (this file) + `RETRO.md` (fill in after the workshop). | So it can be reused and improved for future camps. |
| D7 | 2026-12-21 | Participants are adults with personal Gmail. Sign-up happens in the room, but we ask people to make their blog early. | The age and school-account issues don't apply. Whether Blogger limits many sign-ups from one network is unknown. |
| D8 | 2026-12-21 | Venue is in the US, so Google services work normally. | — |
| D9 | 2026-12-21 | **The agenda is `AGENDA.md` (the facilitator's docx).** Everyone uses **one shared built-in Blogger theme**, chosen by testing Simple, Contempo and Essential. The control-panel CSS is written for that theme. | Nobody replaces their theme, so the F1 risk goes away, and one control panel is enough. |
| D10 | 2026-12-21 | **Upgrade path (v2+): our own fully custom theme**, uploaded via Restore, for maximum customization. Not tonight. | The facilitator wants as much customization as possible. It's the first upgrade if there's time. |
| D11 | 2026-12-21 | Control panel goes in **Add CSS**. If testing shows Add CSS is missing or unreliable, the fallback is a `<style>` block inside an HTML/JavaScript gadget. | F4 isn't confirmed. A gadget works on any theme. |
| D12 | 2026-12-21 | *(provisional default)* Answer versions = clean control panel / panel with presets / panel + 3 effects. | They replace the three theme-file answer versions. |
| D13 | 2026-12-21 | *(provisional default)* Claude builds the archaeology page (8–10 refs + the 4 group questions) and a printable deck of ~12 AI prompt cards. | The agenda calls for both. |
| D14 | 2026-12-21 | *(provisional default)* **English only**, except the bilingual and vertical-text tricks. | The agenda is in English and the venue is in the US. |
| D15 | 2026-12-21 | *(open)* Hosting for materials (GitHub Pages / Netlify) and the pre-workshop message channel. | Decide later. |
| D16 | 2026-12-21 | Way of working: build step by step and debug on the test blog as we go. | The facilitator asked for this. |
| D17 | 2026-12-21 | The facilitator builds their own Blogger blog first, and the slides come from its screenshots. `snippets/tuner.html` generates the CSS, written for the **Simple** theme and not yet tested on Blogger. | Time is short and the flow is not settled; making the blog shows what the flow is. |
| D18 | 2026-12-22 | **Shared theme is Simple** (settles D9). Not yet tested with our CSS on a real blog. | Contempo shortens posts on the homepage and strips line breaks; Simple is plainer and easier to cover. |
| D19 | 2026-12-22 | **Handout is English only** (confirms D14 for the handout). Slides still have a small Chinese line. | The facilitator asked for it. |
| D20 | 2026-12-22 | **Everything participants see is English only**, slides and tuner included. Speaker notes stay in Chinese. `SHOW_ZH` in the slides brings the Chinese lines back. | The facilitator asked for it. |
| D21 | 2026-12-22 | **Materials are hosted on GitHub Pages** from `docs/`: https://nymx22.github.io/wintercamp-blog/ (settles D15). | Free, one link, stays up for later camps. |
| D22 | 2026-12-22 | **Each effect is its own HTML/JavaScript gadget**, not part of Add CSS. 12 effects in `snippets/effects.src.html`. | Pasting new tuner CSS would wipe effects out of Add CSS. A gadget can be removed without touching anything else. |
| D23 | 2026-12-22 | **The writing is three end-of-year lists** (happened / wish had happened / wish for next year), then **a wish for the next person** in the sheet, posted on your own blog. Replaces "bring 150 words" and the hidden-layer exercise. Following uses Blog List and Reading List. | The facilitator's idea. Everyone can write a list, and everyone gets a reply. |
| D24 | 2026-12-22 | **Slides use the look of "A history of blogging v2.pdf"**: blue page, ghost words, grey panel, browser windows, EB Garamond Italic + IBM Plex Sans + Pixelify Sans. Numbers and addresses stay out of the pixel font (its 2 reads as 8). | The facilitator's other deck, so both match. |
| D25 | 2026-12-22 | **Only one list: 10 wishes for next year.** Replaces the three lists in D23. The wish for the next person stays. | Less to write, more time to publish. |
| D26 | 2026-12-22 | **No wish for the next person.** The sheet has three columns: Name, Blog link, My 10 wishes. | The facilitator dropped it. The time goes to publishing and open studio. |

## Facts we still have to check on a real blog (F-list)

Each starts as ❓. Mark it ✅ or ❌ after testing on the test blog.

- F1 ❓ Uploading a theme (Theme → ▼ → Restore) keeps existing gadgets and posts. *Decides whether "upload the answer-version theme" is a safe rescue.*
- F2 ❓ `<Variable>` skin variables show up as pickers in Customize → Advanced for a custom layoutsVersion 3 theme.
- F3 ❓ CSS custom properties (`--bg`) survive inside `<b:skin>`. Fallback: a separate `<style>` block.
- F4 ✅ Add CSS exists and works on the built-in **Simple** theme (tested on a real blog 2026-12-22). Not tested on a custom theme.
- F5 ✅ `class` attributes in post HTML view survive publishing (`<style>` in a post not tested). (Rule regardless: no `<script>` in posts.)
- F6 ⚠️ On Simple, phones get a separate plain mobile theme **without our CSS** (checked with `?m=1`, 2026-12-22). Fix to confirm: Theme → ▾ → Mobile settings → Desktop.
- F7 ✅ The HTML/JavaScript gadget runs `<script>`. (Third-party guides confirm it.)
- F8 ✅ Google Fonts `<link>` works in the theme (self-closed tag, `&amp;` in the URL).
- F9 ❌ `@import` in Add CSS is ignored: Blogger puts about 7,000 characters of its own CSS above it (checked on the real blog 2026-12-22). `voices.css` now uses `@font-face`.
- F10 ✅ `class` and `tabindex` survive in a published post. whisper, crossed and redacted work on the real blog (2026-12-22).
- F11 ✅ Blogger saves non-English characters (emoji, dashes, block shapes) as codes like `&#11088;`, in gadgets and in Add CSS. They work in HTML but break inside `<style>` and `<script>` (found on the real blog, 2026-12-22). Keep emoji in HTML, use `\2014` style escapes in CSS. `effects.html` previews copy this behaviour.
- F12 ⚠️ The Layout page sometimes loads without its Add a Gadget links and pencils. Refresh or use Chrome.
- F13 ❓ Blog List gadget and Reading List: not yet tried on the test blog. Fallback is Link List.
