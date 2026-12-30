# EmotionalProsody.ai

A research site on voice interaction with AI agents and new devices, and the emotional prosody science behind it. Eleven static pages in English, Traditional Chinese (`/zh/`) and Japanese (`/ja/`), no framework.

## Editing
- Text: `content/*.html` (line 1 is the title, line 2 the description, the rest is the page).
- Sources: `tools/sources.py`. Cite with `[[key]]`. Each entry records whether the paper itself, an abstract, or a secondary summary was read.
- Look and behaviour: `assets/site.css`, `assets/site.js` (the listening demo and the guessing test).
- Build: `python3 tools/build.py`, then commit the generated pages at the repo root. Do not edit those by hand. The build stops if a citation has no source, a source is never cited, or an em dash appears.

Every figure needs a source key. Label claims `{{solid}}`, `{{debated}}`, `{{early}}` or `{{view}}`.

## Pages that go out of date
`agents` and `devices` hold product facts checked on 30 December 2026. When you update them, change the date on both pages in all three languages.

## Translations
- Page text: `content/zh/*.html` and `content/ja/*.html`. Menus, labels, footer and source notes: `tools/i18n.py`. Listening demo text: `assets/site.js`.
- English comes first. When an English page changes, change the same page in both languages. The build stops if a translation's citations, labels, links or tags no longer match the English. It does not compare the wording or the numbers, so check those yourself.
- The translations were made with AI and have not been checked by a native speaker.

## Publishing (GitHub Pages)
Deploys from `main`, root. Custom domain `www.emotionalprosody.ai` (CNAME file). GoDaddy DNS: `www` CNAME to `brucebateman.github.io`; apex A records 185.199.108.153, .109.153, .110.153, .111.153. affectiveprosody.ai (and .com) forward to https://www.emotionalprosody.ai.
