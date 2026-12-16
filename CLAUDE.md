# Shura demo site: handoff notes for Claude

Shura (shura.life) is a Muslim, faith-based mental-health platform. This repo is its static review/demo site
(GitHub Pages, branch `main`). The real Next.js app is a separate repo (`shura.life.test`, branch `website-v2`).

## How the site is built
- Pages are static HTML run by `assets/dc-lite.js` (`<template id="dc">`, `{{holes}}`, `<sc-for>`, `<sc-if>`, logic in `<script type="text/plain" id="dc-logic">`). The runtime strips attributes it did not write, so effects must not rely on JS-set classes.
- Shared store `SHURA` sits between `// sakina:start` and `// sakina:end`, duplicated inline in every page.
- CSP: `'self'`, Google Fonts, `unsafe-eval`; no inline scripts.
- Sources live in `_design-src/` (build_home.py, restyle.py, text_fixes.py, icons.py, home_tpl.html, common.css, home.css). Original page sources that restyle.py reads are NOT in this repo (see the zip package `orig/`); keep a copy at `/home/claude/orig`.
- Build (from the build folder): `python3 build_home.py && python3 restyle.py && python3 icons.py`, then copy the sources back into `_design-src/`. Paths in the scripts are hardcoded to `/home/claude/...`.
- `text_fixes.apply()` runs on every page: copy fixes, lazy-loading, logo sizing, Title Case for "A & b" labels.
- Local test: `python3 -m http.server 8765`; Playwright checks need `sessionStorage 'shura.entered'='1'` (entry.js sends first-time visitors to Home).

## Design decisions made so far
- Colours: navy #002677, cobalt #143C9E, rose #8F485C, blush #FFD9E0, lavender #DCE1FF. Fonts: Wix Madefor Display + Instrument Sans.
- Logo: geometric star mark, navy (white on the navy footer via CSS filter), tagline "CONSULT · REFLECT · HEAL" under the SHURA wordmark.
- Home: full-bleed HD arch hero (`assets/img/hero-hd.webp`), no feature bar; alternating white/lavender section bands with hairline dividers; tight spacing.
- Icons: Icons8 glassmorphism only (lock in `icons8.json`). Free plan needs a credit link.
- Therapist cards: lavender card, square glass avatar tiles (blue male, pink female), verified badge, icon chips, three across.
- Calm Corner page was removed everywhere. Services deep-links use `services.html?type=individual|couple|family|child#types`.

## Standing rules (from the owner)
- Never commit secrets or keystore files. Never type passwords. Don't store Aadhaar.
- Therapists and admins need two-step verification; admins must not know therapist passwords.
- Push to branches; never touch the main branch of the real website repo.
- Don't use stock models as real therapists (placeholder avatars until real photos exist).

## Open items
- Name the grievance officer (Help page still shows "[NAME]").
- Licence the hero illustration, stock photos and Icons8 icons.
- Real therapist photos (Touseef) to replace placeholder avatars; "Sister therapist (sample)" shows a verified badge.
- Performance: move the duplicated 54 KB shared store/CSS to external cached files; add `<noscript>` fallback, sitemap/robots, hero preload.
- Hub search, Help contact form, mute video autoplay.
