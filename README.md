# EmotionalProsody.ai

A research site on emotional prosody: the science, the brain, cultures, health, voice AI, uses and the law. Nine static pages, no framework.

## Editing
- Text: `content/*.html` (line 1 is the title, line 2 the description, the rest is the page).
- Sources: `tools/sources.py`. Cite with `[[key]]`. Each entry records whether the paper itself, an abstract, or a secondary summary was read.
- Look and behaviour: `assets/site.css`, `assets/site.js` (the listening demo and the guessing test).
- Build: `python3 tools/build.py`, then commit the generated pages at the repo root. Do not edit those by hand. The build stops if a citation has no source, a source is never cited, or an em dash appears.

Every figure needs a source key. Label claims `{{solid}}`, `{{debated}}`, `{{early}}` or `{{view}}`.

## Publishing (GitHub Pages)
Deploys from `main`, root. Custom domain `www.emotionalprosody.ai` (CNAME file). GoDaddy DNS: `www` CNAME to `brucebateman.github.io`; apex A records 185.199.108.153, .109.153, .110.153, .111.153. affectiveprosody.ai (and .com) forward to https://www.emotionalprosody.ai.
