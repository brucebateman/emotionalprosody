#!/usr/bin/env python3
"""Build the site: python3 tools/build.py
Pages live in content/*.html, sources in tools/sources.py. Output is plain HTML at the repo root.
Markup: [[key]] or [[key,key]] cites sources; {{solid}} {{debated}} {{early}} {{view}} are evidence labels;
{{bars|title|max|label;value;shown text;dim?|...}} draws bars. The build stops on an unknown source or an em dash."""
import html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sources import S
ROOT = pathlib.Path(__file__).parent.parent
SITE = "https://www.emotionalprosody.ai"
PAGES = [("index", "Home"), ("science", "Science"), ("brain", "Brain"), ("cultures", "Cultures"), ("health", "Health"),
         ("machines", "Machines"), ("uses", "Uses"), ("rules", "Rules"), ("sources", "Sources")]
NUM = {k: i + 1 for i, k in enumerate(S)}
EV = {"solid": "Strong evidence", "debated": "Debated", "early": "Early evidence", "view": "Our view"}
SEEN = {"text": "We opened the text.", "abstract": "We opened the abstract or official record, not the full paper.",
        "summary": "Secondary source: a publisher, press or law-firm summary."}
used = set()

def cite(m):
    out = []
    for k in m[1].split(","):
        used.add(k)
        out.append(f'<a href="sources.html#{k}" title="{html.escape(S[k][1])}">{NUM[k]}</a>')
    return '&NoBreak;<sup class="c">[' + ", ".join(out) + "]</sup>"

def bars(m):
    title, top, *rows = m[1].split("|")
    out = [f'<p class="ft">{title}</p>']
    for r in rows:
        label, val, shown, *dim = r.strip().split(";")
        pct = float(val) / float(top) * 100
        pos = f"left:{pct:.1f}%" if pct < 72 else f"right:{100-pct:.1f}%;padding-right:8px;color:light-dark(#fff,#220616)"
        out.append(f'<div class="bar{" dim" if dim else ""}"><span>{label}</span><div class="t"><i style="width:{pct:.1f}%"></i><span class="v" style="{pos}">{shown}</span></div></div>')
    return "\n".join(out)

def refs():
    out, group = [], None
    for k, (g, ref, url, seen, why) in S.items():
        if g != group:
            out.append(("</ol>" if group else "") + f'<h2>{g}</h2><ol class="refs">'); group = g
        out.append(f'<li id="{k}"><b>{NUM[k]}</b><p>{html.escape(ref)}<br><a href="{url}">{html.escape(url)}</a><br><small>Used for: {why} {SEEN[seen]}</small></p></li>')
    return "\n".join(out) + "</ol>"

def build():
    for slug, name in PAGES:
        src = (ROOT / "content" / f"{slug}.html").read_text()
        title, desc, body = src.split("\n", 2)
        body = re.sub(r"\{\{(solid|debated|early|view)\}\}", lambda m: f'<span class="ev {m[1]}">{EV[m[1]]}</span>', body)
        body = re.sub(r"\{\{bars\|(.*?)\}\}", bars, body, flags=re.S)
        body = re.sub(r"\[\[([\w,]+)\]\]", cite, body)
        if "{{refs}}" in body:
            body = body.replace("{{refs}}", refs()).replace("{{count}}", str(len(S)))
        nav = "".join(f'<a href="{"./" if s == "index" else s + ".html"}"{" aria-current=page" if s == slug else ""}>{n}</a>' for s, n in PAGES)
        url = SITE + "/" + ("" if slug == "index" else slug + ".html")
        page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%234a1038'/%3E%3Cpath d='M5 20C9 4 13 6 16 17S24 26 27 9' fill='none' stroke='%23ff7a5c' stroke-width='4' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500..700&amp;family=Inter:wght@400;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="in"><a class="logo" href="./">EmotionalProsody.ai</a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main">
{body.strip()}
</main>
<footer><div class="in"><p>Research compiled December 2026. This site explains research. It is not medical or legal advice. Laws, products and benchmark scores change, so check the linked source before you rely on a figure.</p>
<div class="s"><a href="https://www.bateman.ai">bateman.ai</a><a href="https://www.batemanresearch.com">batemanresearch.com</a><a href="https://www.brucebateman.com">brucebateman.com</a><a href="https://www.elderlycare.io">elderlycare.io</a><a href="https://www.lifein2030.ai">lifein2030.ai</a><a href="https://www.lifein2035.ai">lifein2035.ai</a><a href="https://www.spiderbot.ai">spiderbot.ai</a></div>
<p>© 2026 Bruce Bateman. Part of the Bateman.ai network. affectiveprosody.ai points here.</p></div></footer>
<script src="assets/site.js" defer></script></body></html>
'''
        if "—" in page or "{{" in page:
            sys.exit(f"{slug}: em dash or unfilled marker")
        (ROOT / f"{slug}.html").write_text(page)
    unused = set(S) - used
    if unused:
        sys.exit(f"sources never cited: {sorted(unused)}")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"<url><loc>{SITE}/{'' if s == 'index' else s + '.html'}</loc></url>\n" for s, _ in PAGES) + "</urlset>\n")
    print(f"{len(PAGES)} pages, {len(S)} sources")
build()
