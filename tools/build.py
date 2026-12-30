#!/usr/bin/env python3
"""Build the site: python3 tools/build.py
Pages live in content/*.html, sources in tools/sources.py. Output is plain HTML at the repo root.
Markup: [[key]] or [[key,key]] cites sources; {{solid}} {{debated}} {{early}} {{view}} are evidence labels;
{{bars|title|max|label;value;shown text;dim?|...}} draws bars. The build stops on an unknown source or an em dash."""
import html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from collections import Counter
from sources import S
from i18n import L, PAGE_NAMES, WHY
ROOT = pathlib.Path(__file__).parent.parent
SITE = "https://www.emotionalprosody.ai"
PAGES = ["index", "agents", "devices", "machines", "uses", "rules", "science", "brain", "cultures", "health", "sources"]
NUM = {k: i + 1 for i, k in enumerate(S)}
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
        pos = f"left:{pct:.1f}%" if pct < 72 else (f"right:{100-pct:.1f}%;padding-right:8px" + ("" if dim else ";color:light-dark(#fff,#220616)"))
        out.append(f'<div class="bar{" dim" if dim else ""}"><span>{label}</span><div class="t"><i style="width:{pct:.1f}%"></i><span class="v" style="{pos}">{shown}</span></div></div>')
    return "\n".join(out)

def refs(lang):
    x, out, group = L[lang], [], None
    for k, (g, ref, url, seen, why) in S.items():
        if g != group:
            out.append(("</ol>" if group else "") + f'<h2>{x["groups"].get(g, g)}</h2><ol class="refs">'); group = g
        why = {"en": why, "zh": WHY[k][0], "ja": WHY[k][1]}[lang]
        out.append(f'<li id="{k}"><b>{NUM[k]}</b><p><span lang="en">{html.escape(ref)}</span><br><a href="{url}">{html.escape(url)}</a><br><small>{x["used"]}{why}{x["sep"]}{x["seen"][seen]}</small></p></li>')
    return "\n".join(out) + "</ol>"

def url_of(lang, slug):
    d = L[lang]["dir"]
    return SITE + "/" + (d + "/" if d else "") + ("" if slug == "index" else slug + ".html")

def shape(src):
    """What a translation must share with the English page: citations, labels, tags, ids and links."""
    return Counter(re.findall(r"\[\[[\w,]+\]\]|\{\{(?:solid|debated|early|view|refs|count|bars)|</?\w+|id=\"\w+\"|href=\"[^\"]+\"", src))

def render(lang, slug):
    x = L[lang]
    read = lambda d: (ROOT / "content" / d / f"{slug}.html").read_text()
    src = read(x["dir"])
    diff = (shape(src) - shape(read(""))) + (shape(read("")) - shape(src))
    if diff:
        sys.exit(f"{lang}/{slug}: structure differs from English: {dict(diff)}")
    title, desc, body = src.split("\n", 2)
    body = re.sub(r"\{\{(solid|debated|early|view)\}\}", lambda m: f'<span class="ev {m[1]}">{x["ev"][m[1]]}</span>', body)
    body = re.sub(r"\{\{bars\|(.*?)\}\}", bars, body, flags=re.S)
    body = re.sub(r"\[\[([\w,]+)\]\]", cite, body)
    if "{{refs}}" in body:
        body = body.replace("{{refs}}", refs(lang)).replace("{{count}}", str(len(S)))
    up = "../" if x["dir"] else ""
    nav = "".join(f'<a href="{"./" if s == "index" else s + ".html"}"{" aria-current=page" if s == slug else ""}>{n}</a>' for s, n in zip(PAGES, PAGE_NAMES[lang]))
    file = "" if slug == "index" else slug + ".html"
    langs = "".join(f'<a href="{(up + (o["dir"] + "/" if o["dir"] else "") + file) or "./"}" lang="{o["tag"]}" hreflang="{o["tag"]}"{" aria-current=true" if c == lang else ""}>{o["name"]}</a>' for c, o in L.items())
    alt = "".join(f'<link rel="alternate" hreflang="{o["tag"]}" href="{url_of(c, slug)}">' for c, o in L.items()) + f'<link rel="alternate" hreflang="x-default" href="{url_of("en", slug)}">'
    url = url_of(lang, slug)
    note = f'<p>{x["note"]}</p>' if x["note"] else ""
    page = f'''<!DOCTYPE html>
<html lang="{x["tag"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%234a1038'/%3E%3Cpath d='M5 20C9 4 13 6 16 17S24 26 27 9' fill='none' stroke='%23ff7a5c' stroke-width='4' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{x["fonts"]}&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css"></head><body>
<a class="skip" href="#main">{x["skip"]}</a>
<header class="top"><div class="in"><a class="logo" href="./">EmotionalProsody.ai</a><div class="langs" role="group" aria-label="{x["langs"]}">{langs}</div><nav aria-label="{x["nav"]}">{nav}</nav></div></header>
<main id="main">
{body.strip()}
</main>
<footer><div class="in">{note}<p>{x["foot"]}</p>
<div class="s"><a href="https://www.bateman.ai">bateman.ai</a><a href="https://www.batemanresearch.com">batemanresearch.com</a><a href="https://www.brucebateman.com">brucebateman.com</a><a href="https://www.elderlycare.io">elderlycare.io</a><a href="https://www.lifein2030.ai">lifein2030.ai</a><a href="https://www.lifein2035.ai">lifein2035.ai</a><a href="https://www.spiderbot.ai">spiderbot.ai</a></div>
<p>{x["copy"]}</p></div></footer>
<script src="{up}assets/site.js" defer></script></body></html>
'''
    if "—" in page or "{{" in page:
        sys.exit(f"{lang}/{slug}: em dash or unfilled marker")
    out = ROOT / x["dir"] / f"{slug}.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page)

def build():
    if set(WHY) != set(S):
        sys.exit(f"source notes missing a translation: {set(WHY) ^ set(S)}")
    for lang in L:
        for slug in PAGES:
            render(lang, slug)
    unused = set(S) - used
    if unused:
        sys.exit(f"sources never cited: {sorted(unused)}")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"<url><loc>{url_of(l, s)}</loc></url>\n" for l in L for s in PAGES) + "</urlset>\n")
    print(f"{len(L)} languages, {len(PAGES)} pages each, {len(S)} sources")
build()
