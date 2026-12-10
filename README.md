# Black Currant Guide

Story, science and uses site for the Black Currant (blackcurrantguide.com). It is published by CurrantC™ and built and maintained by Ferrari Digital Studio. It is a sibling of Egg White Science (Bioseutica) and uses the same build system.

**Positioning:** the guide explains the fruit (the history of the ban, the science and the uses) and sends buying intent to currantc.com and wholesale intent to the request form. It does not compete with currantc.com for product terms: H1s and titles lead with the topic, and product names appear only as labels.

## Structure

- `content/`: all copy as Python data (`history.py`, `science.py`, `uses.py`, `ingredients.py`, `engage.py`, `nutrition.py`) plus `about.html` and `privacy.html`
- `illustrations.py`: SVG icons, the hero strig, the blister rust life cycle and the anthocyanin pH strip. Put `[[diagram:rust]]`, `[[diagram:ph]]`, `[[nutrient_chart]]` or `[[nutrition_table]]` in body copy to embed one.
- `photos.py`: Unsplash photo IDs and alt text. Swap in real farm and product photos here once Greg has approved them.
- `templates/`: Jinja2 templates
- `static/`: CSS, JS and favicon
- `build.py`: renders everything into `public/`, including `sitemap.xml`, `robots.txt`, `llms.txt` and `vercel.json`
- `public/`: built output. It is committed, and Vercel serves it as-is with no build step.

## Edit and publish

```bash
pip install jinja2
python3 build.py --base https://blackcurrantguide.com
git add -A && git commit -m "..." && git push   # Vercel deploys on push
```

Every host other than blackcurrantguide.com gets `X-Robots-Tag: noindex`, so preview URLs stay out of search.

## Request form and analytics

- The form posts to the Supabase edge function `bcg-request` (Agency-OS project). Each submission inserts a row into `outbound.inbound_requests` with `client_id = 'currantc'` and `source = 'black_currant_guide'`, adds an `inbound_request` signal to `outbound.signals` when a company domain is known, and POSTs to the Make webhook "Black Currant Guide - wholesale request" (scenario 7391916), which emails Lorenzo. Override the webhook with the `BCG_NOTIFY_WEBHOOK_URL` secret.
- Cookieless analytics post to `bcg-track`, which writes to `outbound.site_events` with `client_id = 'currantc'`, `site = 'blackcurrantguide'`.
- Both functions allow `blackcurrantguide.com`, `black-currant-guide*.vercel.app` and localhost. Add origins with the `BCG_ALLOWED_ORIGINS` secret.

## Content rules (CurrantC fact sheet)

- Always "Black Currant" and "Red Currant" capitalized, and "CurrantC™" with the ™.
- New York's first commercial currant farm, never America's first. America's only dedicated currant nursery.
- "The federal government" banned currants, not Congress. Never say currants are legal everywhere now.
- No health, medical, organic or "x times" nutrition claims. Nutrient figures come from USDA FoodData Central, shown as values.
- No prices, minimums or lead times. Name only Montezuma Winery and Current Cassis as customers. Never quote Greg Quinn.
- Greg Quinn approves all copy and photos before the site is indexed or promoted.

## Interactive pieces (v2)

- Content markers rendered at build time: `[[calculator]]` (fruit calculator, brewing and frozen pages),
  `[[state_map]]` (state rules map, also on the home page), `[[diagram:rust]]`, `[[diagram:ph]]`,
  `[[nutrient_chart]]`, `[[nutrition_table]]`.
- State rules live in `content/states.py`, each with a source link. Re-check every source before republishing.
  The map shapes are `content/us_states.json` (us-atlas, simplified).
- Myth or fact cards: `MYTHS` in `content/engage.py`.
- Search: `build.py` writes `/search.json` (titles, headings, descriptions, body keywords). `⌘K`, `Ctrl K` or `/` opens it.
- Articles with three or more sections get an "On this page" list and a reading time.
- Fonts are self-hosted from `static/fonts` (Young Serif, Public Sans variable). No Google Fonts request.
- Speculation rules prerender likely next pages; the tracker waits until a prerendered page is actually opened.
- New tracker events: `map`, `myth`, `calc`, `search` (allowed in the `bcg-track` edge function).
