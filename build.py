#!/usr/bin/env python3
"""Build the Black Currant Guide into ./public.

Usage: python3 build.py [--base https://blackcurrantguide.com]
"""
import argparse
import datetime as dt
import html
import json
import re
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

import illustrations as ill
import photos as ph
from content.engage import FINDER
from content.history import ARTICLES as HISTORY, TIMELINE
from content.ingredients import INGREDIENTS, INGREDIENT_SALES
from content.nutrition import BLACK_CURRANT_TABLE, FOODS, NUTRIENTS, NUTRIENT_NOTES, chart_data
from content.science import ARTICLES as SCIENCE
from content.uses import USES

ROOT = Path(__file__).parent
OUT = ROOT / "public"
SITE = "Black Currant Guide"
PROD_HOST = r"(www\.)?blackcurrantguide\.com"
REVIEWED = "December 2026"
REVIEWED_ISO = "2026-12-10"

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="https://blackcurrantguide.com")
BASE = ap.parse_args().base.rstrip("/")

ORG = {"@type": "Organization", "@id": "https://www.currantc.com/#org", "name": "CurrantC",
       "url": "https://www.currantc.com", "founder": {"@type": "Person", "name": "Greg Quinn"}, "foundingDate": "2004",
       "address": {"@type": "PostalAddress", "addressLocality": "Staatsburg", "addressRegion": "NY", "addressCountry": "US"}}

# ---------------------------------------------------------------- data prep
HERO_WIDTHS = (800, 1200, 1800, 2400)
ing_by_slug = {}
for p in INGREDIENTS:
    p["href"] = f"/ingredients/{p['slug']}/"
    p["icon_svg"] = ill.icon(p["icon"])
    p["photo_hero"] = ph.img(p["photo"], (4, 3), "(max-width: 760px) 100vw, 440px", eager=True)
    p["photo_card"] = ph.img(p["photo"], (4, 3), "(max-width: 700px) 100vw, 360px", alt="")
    ing_by_slug[p["slug"]] = p

use_by_slug = {}
for u in USES:
    u["href"] = f"/uses/{u['slug']}/"
    u["icon_svg"] = ill.icon(u["icon"])
    u["photo_card"] = ph.img(u["photo"], (4, 3), "(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 380px", alt="")
    u["photo_thumb"] = ph.img(u["photo"], (1, 1), "72px", widths=(160, 320), alt="")
    u["photo_hero"] = ph.img(u["photo"], (16, 7), "100vw", eager=True, widths=HERO_WIDTHS)
    for s in u["ingredients"]:
        assert s in ing_by_slug, (u["slug"], s)
    use_by_slug[u["slug"]] = u
for p in INGREDIENTS:
    for s in p["uses"]:
        assert s in use_by_slug, (p["slug"], s)

for group, base in ((HISTORY, "/history/"), (SCIENCE, "/science/")):
    for a in group:
        a["href"] = f"{base}{a['slug']}/"
        a["icon_svg"] = ill.icon(a["icon"])
        a["photo_hero"] = ph.img(a["photo"], (16, 7), "100vw", eager=True, widths=HERO_WIDTHS)
        assert len(a["title"]) <= 62, (a["slug"], len(a["title"]))
for u in USES:
    assert len(u["title"]) <= 62, (u["slug"], len(u["title"]))
for p in INGREDIENTS:
    assert len(p["title"]) <= 62, (p["slug"], len(p["title"]))


# ---------------------------------------------------------------- server-rendered widgets
def fmt(v, unit):
    s = f"{v:g}" if v < 10 else f"{v:,.0f}" if v >= 100 else f"{v:g}"
    return f"{s} {unit}"


def nutrient_chart(key="vitc"):
    n = next(x for x in NUTRIENTS if x["key"] == key)
    rows = sorted(FOODS, key=lambda f: -f["v"][key])
    top = max(f["v"][key] for f in FOODS)
    chips = "".join(
        f'<button type="button" data-n="{x["key"]}" aria-pressed="{"true" if x["key"] == key else "false"}">{x["label"]}</button>'
        for x in NUTRIENTS)
    lis = "".join(
        f'<li data-food="{f["key"]}" class="{"is-hero" if f.get("hero") else ""}{" is-dried" if f["kind"] == "dried" else ""}" style="--w:{f["v"][key] / top * 100:.1f}%">'
        f'<span class="nc-label">{f["label"]}</span><span class="nc-track"><span class="nc-bar"></span><span class="nc-dot"></span></span>'
        f'<span class="nc-val">{fmt(f["v"][key], n["unit"])}</span></li>' for f in rows)
    bc = FOODS[0]["v"][key]
    dv = f'{round(bc / n["dv"] * 100)}% of the Daily Value' if n["dv"] else ""
    data = json.dumps(chart_data(), ensure_ascii=False).replace("</", "<\\/")
    return f'''<figure class="nutchart" data-nut>
<div class="nc-chips" role="group" aria-label="Choose a nutrient">{chips}</div>
<p class="nc-summary" aria-live="polite"><b>Black Currant:</b> <span class="nc-sv">{fmt(bc, "kcal") + " per 100 g" if key == "kcal" else fmt(bc, n["unit"]) + " " + n["lower"] + " per 100 g"}{", " + dv if dv else ""}</span></p>
<ol class="nc-rows">{lis}</ol>
<p class="nc-note">{NUTRIENT_NOTES[key]}</p>
<figcaption>Per 100 g, raw unless marked dried. Source: USDA FoodData Central (SR Legacy). Daily Values: FDA, adults.</figcaption>
<script type="application/json" id="nut-data">{data}</script>
</figure>'''


def nutrition_table():
    rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in BLACK_CURRANT_TABLE)
    return (f'<div class="table-scroll"><table class="spec"><thead><tr><th>Nutrient</th><th>Per 100 g, raw</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="table-note">Source: USDA FoodData Central, "Currants, european black, raw" (FDC 173963).</p>')


WIDGETS = {
    "[[diagram:rust]]": ill.rust_cycle,
    "[[diagram:ph]]": ill.ph_strip,
    "[[nutrient_chart]]": nutrient_chart,
    "[[nutrition_table]]": nutrition_table,
}


def render_body(s):
    for k, fn in WIDGETS.items():
        if k in s:
            s = s.replace(k, fn())
    assert "[[" not in s, s[s.index("[["):s.index("[[") + 40]
    s = s.replace('<table class="spec compare">', '<table class="spec compare">')
    return s


# ---------------------------------------------------------------- rendering helpers
env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                  trim_blocks=True, lstrip_blocks=True)
VERSION = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M")
COMMON = dict(site_name=SITE, version=VERSION, year=2026, reviewed=REVIEWED, history=HISTORY, science=SCIENCE,
              uses=USES, ingredients=INGREDIENTS, all_ingredients=INGREDIENTS)
pages = []


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()


def ld(obj):
    return json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False).replace("</", "<\\/")


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + h} for i, (n, h) in enumerate(items)]}


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def full_title(t):
    suffix = " | Black Currant Guide"
    return t + suffix if len(t) + len(suffix) <= 68 else t


def write(path, template, priority=0.6, **ctx):
    out = OUT / "404.html" if path == "/404" else OUT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    ctx.setdefault("canonical", BASE + path)
    out.write_text(env.get_template(template).render(**COMMON, **ctx), encoding="utf-8")
    if path != "/404":
        pages.append((path, priority))


def safe_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def og(photo_key):
    return ph.url(photo_key, 1200, 630)


# ---------------------------------------------------------------- build
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
shutil.copytree(ROOT / "static", OUT / "static")

website_ld = {"@type": "WebSite", "@id": BASE + "/#site", "name": SITE, "url": BASE + "/",
              "publisher": {"@id": ORG["@id"]}, "inLanguage": "en"}

finder = []
for fid, q, business, slug, why in FINDER:
    p = ing_by_slug[slug]
    finder.append({"id": fid, "q": q, "business": business, "slug": slug, "h1": p["h1"], "why": why,
                   "href": p["href"], "photo": ph.img(p["photo"], (4, 3), "(max-width: 800px) 100vw, 420px", alt="")})

write("/", "home.html", 1.0, section="home",
      page_title="Black Currant Guide: history, science and uses of the Black Currant",
      description="Why Black Currants were banned in the US, what's in them, and how brewers, distillers, bakers and cooks use Black Currant concentrate, frozen and dried fruit.",
      og_image=og("berries_table"),
      strig=ill.strig(), timeline=TIMELINE, nutrient_chart=nutrient_chart(), rust=ill.rust_cycle(),
      finder=finder, finder_json=safe_json({f["id"]: f for f in finder}),
      jsonld=[ld(ORG), ld(website_ld)])

# History
write("/history/", "page.html", 0.9, section="history", kind="index", items=HISTORY, index_timeline=TIMELINE,
      heading="History", tagline="How a disease of pine trees took the Black Currant off American farms, and how it came back.",
      hero_photo=ph.img("ledger", (16, 7), "100vw", eager=True, widths=HERO_WIDTHS),
      crumbs=[("Home", "/"), ("History", None)],
      page_title=full_title("The history of the Black Currant in America"),
      description="The federal Black Currant ban, white pine blister rust, the 2003 New York repeal, current state restrictions, and Black Currants around the world.",
      og_image=og("ledger"), jsonld=[ld(breadcrumb([("Home", "/"), ("History", "/history/")]))])

# Science
write("/science/", "page.html", 0.9, section="science", kind="index", items=SCIENCE,
      heading="Science", tagline="What is in a Black Currant, why it looks and tastes the way it does, and how it compares with other fruit.",
      hero_photo=ph.img("berries_heap", (16, 7), "100vw", eager=True, widths=HERO_WIDTHS),
      crumbs=[("Home", "/"), ("Science", None)],
      page_title=full_title("Black Currant science: nutrition, color and flavor"),
      description="Black Currant nutrition facts from USDA data, anthocyanins and color, flavor chemistry, seed oil, and comparisons with blueberries and Zante currants.",
      og_image=og("berries_heap"), jsonld=[ld(breadcrumb([("Home", "/"), ("Science", "/science/")]))])

for group, sect, label in ((HISTORY, "history", "History"), (SCIENCE, "science", "Science")):
    for a in group:
        crumbs = [("Home", "/"), (label, f"/{sect}/"), (a["name"], a["href"])]
        article = {"@type": "Article", "headline": a["title"], "description": a["description"], "author": {"@id": ORG["@id"]},
                   "publisher": {"@id": ORG["@id"]}, "datePublished": REVIEWED_ISO, "dateModified": REVIEWED_ISO,
                   "mainEntityOfPage": BASE + a["href"], "inLanguage": "en", "image": og(a["photo"]),
                   "citation": [u for _, u in a["sources"]]}
        related = [x for x in group if x is not a][:3]
        write(a["href"], "page.html", 0.8, section=sect, kind="article", og_type="article",
              heading=a["name"], tagline=a["lede"], body=render_body(a["body"]), faqs=a["faqs"], sources=a["sources"],
              hero_photo=a["photo_hero"], crumbs=crumbs[:-1] + [(a["name"], None)], related=related,
              aside_items=[ing_by_slug[s] for s in a.get("ingredients", [])], aside_heading="Formats",
              reviewed_note="Photos are licensed stock from Unsplash.",
              page_title=full_title(a["title"]), description=a["description"], og_image=og(a["photo"]),
              jsonld=[ld(article), ld(breadcrumb(crumbs)), ld(faq_ld(a["faqs"]))])

# Uses
write("/uses/", "page.html", 0.9, section="uses", kind="index", index_style="grid", items=USES,
      heading="Uses", tagline="How brewers, distillers, cider and mead makers, winemakers, bakers, cafés, bars and chefs work with Black Currants.",
      hero_photo=ph.img("cocktail_rocks", (16, 7), "100vw", eager=True, widths=HERO_WIDTHS),
      crumbs=[("Home", "/"), ("Uses", None)],
      page_title=full_title("Black Currant uses in brewing, baking and drinks"),
      description="How businesses use Black Currants: brewing, cassis and liqueurs, cider and mead, fruit wine, baking, cafés, ice cream, cocktails and savory cooking.",
      og_image=og("cocktail_rocks"), jsonld=[ld(breadcrumb([("Home", "/"), ("Uses", "/uses/")]))])
for u in USES:
    crumbs = [("Home", "/"), ("Uses", "/uses/"), (u["name"], u["href"])]
    blocks = [ld(breadcrumb(crumbs)), ld(faq_ld(u["faqs"]))]
    write(u["href"], "page.html", 0.8, section="uses", kind="use",
          heading=u["name"], tagline=u["lede"], body=render_body(u["body"]), faqs=u["faqs"], sources=u["sources"],
          hero_photo=u["photo_hero"], crumbs=crumbs[:-1] + [(u["name"], None)],
          aside_items=[ing_by_slug[s] for s in u["ingredients"]], aside_heading=f"Formats for {u['name'].lower()}",
          show_form=True, reviewed_note="Photos are licensed stock from Unsplash.",
          page_title=full_title(u["title"]), description=u["description"], og_image=og(u["photo"]), jsonld=blocks)

# Ingredients
write("/ingredients/", "page.html", 0.9, section="ingredients", kind="index", index_style="ingredients", items=INGREDIENTS,
      heading="Ingredient formats", tagline="The Black Currant formats CurrantC™ sells to businesses, what each one is, and what it's best for.",
      crumbs=[("Home", "/"), ("Ingredients", None)],
      page_title=full_title("Black Currant ingredients: concentrate, frozen, dried"),
      description="Black Currant concentrate (5:1), IQF frozen black and Red Currants, dried Black Currants, no-sugar-added preserves and nectar: what each is and how to use it.",
      og_image=og("frozen"), jsonld=[ld(breadcrumb([("Home", "/"), ("Ingredients", "/ingredients/")]))])
for p in INGREDIENTS:
    crumbs = [("Home", "/"), ("Ingredients", "/ingredients/"), (p["h1"], p["href"])]
    page_ld = {"@type": "WebPage", "name": p["h1"], "description": p["lede"], "url": BASE + p["href"],
               "publisher": {"@id": ORG["@id"]}, "isPartOf": {"@id": BASE + "/#site"},
               "about": {"@type": "Product", "name": p["name"], "brand": {"@type": "Brand", "name": "CurrantC"},
                         "manufacturer": {"@id": ORG["@id"]}, "url": p["shop"]}}
    write(p["href"], "ingredient.html", 0.8, section="ingredients", p=p, body=render_body(p["body"]),
          page_uses=[use_by_slug[s] for s in p["uses"]],
          page_title=full_title(p["title"]), description=p["description"], og_image=og(p["photo"]),
          jsonld=[ld(page_ld), ld(breadcrumb(crumbs)), ld(faq_ld(p["faqs"]))])

# About, wholesale, privacy, 404
ABOUT = (ROOT / "content" / "about.html").read_text(encoding="utf-8")
write("/about/", "page.html", 0.5, section="about", kind="about", heading="About the Black Currant Guide",
      tagline="Who publishes this guide, and how it is written.", body=ABOUT,
      hero_photo=ph.img("farm_aerial", (16, 7), "100vw", eager=True, widths=HERO_WIDTHS),
      crumbs=[("Home", "/"), ("About", None)],
      page_title=full_title("About the Black Currant Guide and CurrantC"),
      description="The Black Currant Guide is published by CurrantC, founded in 2004 by Greg Quinn at Walnut Grove Farm in Staatsburg, New York.",
      og_image=og("farm_aerial"), jsonld=[ld(ORG), ld(breadcrumb([("Home", "/"), ("About", "/about/")]))])

write("/wholesale/", "page.html", 0.7, section="wholesale", kind="wholesale", heading="Samples and wholesale",
      tagline="Black Currant concentrate, frozen and dried fruit, preserves and nectar for businesses in the United States.",
      body=("<p>Tell us what you're making and which format you're considering. CurrantC™ will reply by email with a sample, "
            "wholesale pricing or an answer to your question. Not sure which format fits? Start with the "
            '<a href="/ingredients/">ingredient formats</a>, or just describe your product below.</p>'
            f'<p>Shopping for yourself? Retail orders are on <a href="https://www.currantc.com">currantc.com</a>, and the '
            f'<a href="{INGREDIENT_SALES}">ingredient sales</a> collection lists the larger pack sizes.</p>'),
      show_form=True, form_heading="Your request", form_intro="CurrantC™ replies by email.",
      crumbs=[("Home", "/"), ("Samples and wholesale", None)],
      page_title=full_title("Black Currant samples and wholesale pricing"),
      description="Request a sample or wholesale pricing for Black Currant concentrate, IQF frozen black and Red Currants, dried Black Currants, preserves and nectar.",
      jsonld=[ld(breadcrumb([("Home", "/"), ("Samples and wholesale", "/wholesale/")]))])

PRIVACY = (ROOT / "content" / "privacy.html").read_text(encoding="utf-8")
write("/privacy/", "page.html", 0.2, section="privacy", kind="privacy", heading="Privacy notice", body=PRIVACY,
      crumbs=[("Home", "/"), ("Privacy", None)], page_title=full_title("Privacy notice"),
      description="How the Black Currant Guide handles details sent through its wholesale request form. No cookies.", jsonld=[])

write("/404", "page.html", section="", kind="404", heading="That page isn't here",
      body='<p>The address may have changed. Try the <a href="/history/">history</a>, <a href="/science/">science</a>, '
           '<a href="/uses/">uses</a> or the <a href="/">home page</a>.</p>',
      page_title="Page not found | Black Currant Guide", description="Page not found.", jsonld=[], canonical=BASE + "/404")

# ---------------------------------------------------------------- Vercel config (noindex off the production host)
vj = {
    "$schema": "https://openapi.vercel.sh/vercel.json",
    "buildCommand": "", "installCommand": "", "outputDirectory": "public",
    "cleanUrls": True, "trailingSlash": True,
    "headers": [
        {"source": "/(.*)", "missing": [{"type": "host", "value": PROD_HOST}],
         "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]},
        {"source": "/(.*)", "headers": [
            {"key": "X-Content-Type-Options", "value": "nosniff"},
            {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
            {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
            {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=()"}]},
        {"source": "/static/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
    ],
}
(ROOT / "vercel.json").write_text(json.dumps(vj, indent=2) + "\n")

# ---------------------------------------------------------------- crawl files
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
urls = "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{REVIEWED_ISO}</lastmod><priority>{pr:.1f}</priority></url>" for p, pr in pages)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8")
llms = ["# Black Currant Guide", "",
        "> The history, science and uses of the Black Currant (Ribes nigrum): the US federal ban and white pine blister rust, "
        "state restrictions, USDA nutrition data, anthocyanins and flavor chemistry, and how breweries, distilleries, cideries, "
        "wineries, bakeries, cafés and restaurants use Black Currant concentrate, frozen and dried fruit. Published by CurrantC, "
        "Walnut Grove Farm, Staatsburg, New York. Makes no health claims.", "",
        "## History"] + [f"- [{a['name']}]({BASE}{a['href']}): {strip_tags(a['lede'])}" for a in HISTORY]
llms += ["", "## Science"] + [f"- [{a['name']}]({BASE}{a['href']}): {strip_tags(a['lede'])}" for a in SCIENCE]
llms += ["", "## Uses"] + [f"- [{u['name']}]({BASE}{u['href']}): {u['short']}" for u in USES]
llms += ["", "## Ingredient formats"] + [f"- [{p['h1']}]({BASE}{p['href']}): {p['tagline']}" for p in INGREDIENTS]
llms += ["", "## Contact", f"- [Samples and wholesale]({BASE}/wholesale/)", "- Retail: https://www.currantc.com", ""]
(OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")

print(f"Built {len(pages)} pages into {OUT} for {BASE}")
