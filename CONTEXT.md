# Decks: working context

Handover notes for picking this work up in a new session. Covers the 1st Central app handover deck and the changes made to the shared Hoxton slides template along the way. Last updated 7 October 2026 (repo reorganised for Vercel the same day).

## Repo layout

```
decks/
  CONTEXT.md                      this file
  vercel.json                     Vercel config: serves projects/ as static files, noindex headers
  .vercelignore                   keeps build.py, markdown and tools/ out of the deployment
  tools/shots.mjs                 Playwright screenshot + overflow check for any deck
  projects/<year>/<client>/<phase>/<deck>/
    2026/first-central/handover/app/
      build.py                    SOURCE OF TRUTH: generates index.html
      index.html                  the deck (generated, 55 slides)
      OUTLINE.md                  slide-by-slide copy and presenter notes, in markdown
      deck.css, deck.js, logo.js  copied unchanged from theshoreditchway (see below)
      assets/                     screenshots and headshots
```

Phases are named as Austin dictates them (discovery, handover, ...). A phase can hold several decks: handover will get `app/`, `build/` and `credentials/` for documents 1 to 3.

## Publishing

- Vercel serves `projects/` as plain static files. No build step, no install, no framework. Push to main and it deploys.
- URL = folder path: `projects/2026/first-central/handover/app/` is served at `/2026/first-central/handover/app/`.
- `.vercelignore` keeps `build.py`, all `.md` files and `tools/` out of the deployment. Unused files in `assets/` are still served, so delete them from the deck folder if they shouldn't be public.
- `/` has no index page (404). Every response carries `X-Robots-Tag: noindex` and `Referrer-Policy: no-referrer`.
- The URL names the client, so anyone with one link can guess others. Password protection can be added later if needed.
- `index.html` is committed (`build.py` runs locally). Run `python3 build.py` before pushing.

## The 1st Central deck

**What it is:** a 55-slide presentation for walking 1st Central through the handover of the Picnic and Motivo mobile apps (Capacitor wrappers around the Picnic and Motivo web apps, iOS and Android). Austin presents it and talks from the presenter notes.

**Source document:** `1st Central - Handover 1 - App Handover Booklet` (v1.0, 27 September 2026, docx exported to markdown, was in `~/Downloads`). It is document 1 of 3. Document 2 (Build & Repository) and Document 3 (Credentials & Assets) get their own sessions later, and the deck points to them by number.

**Chapters:**
1. 01. The apps: scope, versions, architecture, phone features, supported OS, environments, links
2. 02. Change management: what needs a new store build, Apple guideline 2.5.2
3. 03. Push notifications: Firebase projects and topics, sending a broadcast, UAT checks, APNs key, limits
4. 04. Release management: store access, Apple and Google release steps (roadmap slides), Publish changes warning, holding a release, review times, rejections, pre-submission checklist
5. 05. Maintenance: schedule, upgrades and renewals, dependencies and domains
6. 06. Known issues: four issue slides (case layout), troubleshooting tables, tools, rolling back, who to contact
7. 07. Closure: still to do, access and sign-off, close, contact

### How to edit

- Edit `build.py`, then run `python3 build.py` (writes `index.html` next to it). Don't hand-edit `index.html`; the next build overwrites it.
- `build.py` has small helpers per layout (`rows`, `steps`, `table`, `compare`, `split`, `roadmap`, `case`, `statement`, `divider`) and a deck-level `<style>` block at the bottom for deck-only CSS.
- Presenter notes are the `ns=[...]` lists. They render into `<aside class="notes">` and show in the notes drawer (press N, or hover the right edge and click the chevron).
- `OUTLINE.md` mirrors the copy for review. `build.py` wins if they disagree. The last few tweaks (orange "??", Links hyperlinks, new screenshots, formal agenda lines) are in `build.py`; the agenda lines are also in OUTLINE.
- Check every change with `tools/shots.mjs` (below) and look at the screenshots of the slides you changed.

### Facts and decisions from review (round 1 and after)

- Picnic: iOS awaiting Apple approval (expected the week of 7 Oct 2026). Android approved. Not yet public on either store.
- Motivo: live on both stores.
- Firebase projects already belong to 1st Central. No ownership transfer needed.
- Android certificate chain issue on older Android versions is NOT resolved. It sits with DCL (server side). The deck says what to check once DCL's fix is live, and never to bypass SSL in the app.
- Shoreditch comes off App Store Connect, Google Play Console, Firebase and Apple Developer 4 weeks after Picnic's iOS approval.
- Support period end date: still to be confirmed (in notes only).
- Who to contact slide: Andrew Burton (Founder and CEO, andrew@shoreditchdesignstudio.com), Sean Ayeltigah (Design Director, sean@shoreditchdesignstudio.com), Austin Joseph (Technical Project Manager, austin@shoreditchdesignstudio.com). Names, emails and headshots came from the `kudos` repo (`kudos/config/members.ts`). Headshots are 120px-wide pill shapes, vertically centred.
- Contact slide: "Questions??" with the ?? in orange, Austin Joseph, austin@shoreditchdesignstudio.com.
- Links slide: real URLs from the booklet are orange hyperlinks that open in a new tab. Picnic's store cells stay plain text (no public listing yet).
- Slides 18 and 20 use full-resolution Firebase screenshots (`firebase-messaging.png`, `firebase-compose.png`). `image1.png` and `image2.png` are the old booklet crops and are no longer used. `image3.png` (App Store Connect) is still used and is low-res (602px); a sharper capture would help.
- Copy Austin wrote or approved that goes beyond the booklet (worth a final read): the notes on "Who to contact" (Austin first contact, Andrew and Sean for escalation), the App Store Connect lede ("set Manual release on the version page, before you submit"), and notes saying Shoreditch keeps account access for 4 weeks after Picnic iOS approval.

### Open items

- Cover date still shows the booklet date (27 September 2026). Swap for the session date.
- Logo is the Shoreditch mark. Not decided whether to use a 1st Central logo.
- Feedbucket: the deck needs hosting at a public URL plus the Feedbucket embed snippet before feedback can be collected there. No Feedbucket MCP was connected in the original session. If hosting on Vercel, consider protection since it's client content.
- Hoxton developer-processes deck (`sandbox/hoxton/developer-processes`) still has an older copy of deck.css/deck.js without the changes below.

## Copy voice

- Slide copy and presenter notes are in Austin's speaking voice: first person ("we" = Shoreditch, "you" = 1st Central), plain words, about 50% Simplified Technical English, British spelling.
- No punchy staccato fragments or slogan lines ("Two apps, one codebase."). Full natural sentences joined with "and", "so", "which".
- No AI-sounding filler, no euphemisms, little jargon. Where jargon stays (Capacitor, topic, APNs), the notes explain it in a line.
- Exception: agenda and divider subtitles are formal and descriptive ("Changes that require a new store submission").
- Headings follow the Hoxton rules: short noun phrases, chapter index `01.` to `07.` on every heading in a chapter.
- No em dashes in body copy.
- Every `Title — text` item in OUTLINE.md renders as coral index, black title (`.body-title`), grey text (`.body-text`) at the template's standard sizes.
- Orange (`<span class="coral">`) is used to highlight key phrases on statement slides.

## Shared template: theshoreditchway

The deck system is the `hoxton-slides` skill in `../theshoreditchway/skills/hoxton-slides/` (repo `shoreditchdesign/theshoreditchway`, deployed on Vercel, every push to main redeploys). `deck.css`, `deck.js` and `logo.js` are copied into each deck unchanged. Change them in theshoreditchway first, then copy into the deck. These changes were made there in this session (UNCOMMITTED at the time of writing, mixed with Austin's own earlier uncommitted edits):

- **Presenter notes drawer** (deck.js): per-slide `<aside class="notes">`, hidden on the slide. A tab with a left-pointing chevron hides off the right edge and slides in when the cursor is within 48px of it. Click it or press N to open a 20vw drawer with the slide number, title and notes. The chevron in the drawer, N or Esc closes it. The slide rescales into the space to the left so the drawer never covers it.
- **Contents titles**: headings with `<br>` no longer run words together in the index panel and notes title.
- **Frame**: 64px (`--space-6`) padding on every side. Logo at top 64px, right 64px.
- **Footer** (deck.js injects, deck.css styles): page number / chapter (from `data-section`) / "Shoreditch Design Studio", 12px uppercase Cabinet Grotesk, 3-column grid: left-aligned, centred, right-aligned. Full slide width on every layout. Its bottom edge sits on the 64px line, mirroring the logo; slides with a footer get `padding-bottom: 64 + 12 + 32px` so content stops 32px above it. On roadmap slides the items over the dark panel turn light. `data-footer="off"` skips it; the cover is off by default and drops back to 64px bottom padding.
- **Cover**: title block anchored to the bottom (`.cover`, margin-top auto).
- **Dividers**: title block centred vertically.
- **Contact**: title centred vertically, contact details pinned to the bottom of the content area.
- **Metric labels** (`.metric .label`): 19px (lede size), max-width 320px, for legibility.
- Docs updated to match: `design-notes.md` §2 and §6, `SKILL.md` (deck.js file row, workflow step 5, hard rules "Frame" bullet).

Deck-only CSS (in build.py's style block, not the template): agenda chapter names at 19px, black metric values on "Supported phones", contact-person pill photos, link styling, `.coral` span.

## Checking slides

`tools/shots.mjs` screenshots every slide and flags elements near the bottom edge or past the right edge:

```sh
# one-time, from the repo root (node_modules is gitignored):
npm i --no-save playwright-core
# then:
node tools/shots.mjs "$PWD/projects/2026/first-central/handover/app/index.html" /path/to/out-dir
```

It uses Playwright's own Chromium (already cached at `~/Library/Caches/ms-playwright`; if the installed playwright-core wants a newer build than is cached, it falls back to the newest cached headless shell). There is no Google Chrome on this Mac, and Vivaldi hangs in headless mode. Hits on `split-media`, `roadmap-panel` and `media-full` are expected (they're full-bleed). Combine screenshots into grids with PIL to review several at once.
