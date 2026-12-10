"""SVG illustrations for the Black Currant Guide.

Icons share a 48x48 grid, a 2px stroke and round caps; '.f' parts take a fill. Colors come
from CSS custom properties, so the same artwork works on light and dark sections.
"""
import math

_ICONS = {
    "berry": '<circle cx="20" cy="27" r="9"/><circle class="f" cx="31" cy="31" r="7"/><path d="M20 18c2-6 6-9 12-10M31 24c0-6-1-11-4-15"/><path d="M29 8c4-2 9-1 11 2-4 2-8 2-11-2z"/>',
    "ledger": '<path d="M10 9h22a4 4 0 0 1 4 4v26H14a4 4 0 0 1-4-4z"/><path d="M10 35a4 4 0 0 1 4-4h22"/><path d="M16 16h13M16 21h13M16 26h8"/><path class="f" d="M38 13l3 2v22l-3 2z"/>',
    "pine": '<path d="M24 5l-8 10h5l-9 11h6l-10 12h32l-10-12h6l-9-11h5z"/><path d="M24 38v6"/>',
    "map": '<path d="M6 12l11-4 14 4 11-4v28l-11 4-14-4-11 4z"/><path d="M17 8v28M31 12v28"/><circle class="f" cx="24" cy="21" r="3"/>',
    "globe": '<circle cx="24" cy="24" r="16"/><path d="M8 24h32M24 8c5 5 7 10 7 16s-2 11-7 16c-5-5-7-10-7-16s2-11 7-16z"/>',
    "leaf": '<path d="M24 41V22"/><path d="M24 22c-2-7-8-11-14-11 1 4 2 7 5 9-3 1-5 3-6 6 5 1 10 0 15-4z"/><path d="M24 22c2-7 8-11 14-11-1 4-2 7-5 9 3 1 5 3 6 6-5 1-10 0-15-4z"/><path class="f" d="M24 22c-3-5-3-10 0-15 3 5 3 10 0 15z"/>',
    "drop": '<path d="M24 6c-6 9-12 16-12 23a12 12 0 0 0 24 0c0-7-6-14-12-23z"/><path class="f" d="M14 31h20a10 10 0 0 1-20 0z"/>',
    "nose": '<path d="M12 30c6-12 8-20 12-22"/><path d="M24 8c2 8 4 14 10 20 2 2 0 6-4 6-2 0-4-1-6-1s-4 1-6 1c-5 0-7-3-4-6"/><path d="M33 12c3 0 5 2 5 4M36 7c4 1 6 4 6 7"/>',
    "seed": '<ellipse cx="24" cy="24" rx="9" ry="14" transform="rotate(25 24 24)"/><path class="f" d="M24 14c3 4 3 14-2 20-1-7-1-14 2-20z"/>',
    "compare": '<circle cx="16" cy="26" r="9"/><circle class="f" cx="33" cy="26" r="9"/><path d="M16 17v-6M33 17c0-4 2-6 5-7"/>',
    "grape": '<circle cx="18" cy="18" r="5"/><circle cx="28" cy="18" r="5"/><circle cx="23" cy="26" r="5"/><circle class="f" cx="33" cy="26" r="5"/><circle cx="18" cy="34" r="5"/><circle cx="28" cy="34" r="5"/><path d="M23 13c0-4 2-6 6-8"/>',
    "family": '<circle class="f" cx="14" cy="30" r="7"/><circle cx="27" cy="32" r="5"/><circle cx="36" cy="24" r="6"/><path d="M14 23c2-8 8-14 18-16M27 27c0-6 2-12 5-20M36 18c0-5-2-8-4-11"/>',
    "beer": '<path d="M13 15h18v22a4 4 0 0 1-4 4H17a4 4 0 0 1-4-4z"/><path d="M31 20h3a4 4 0 0 1 4 4v5a4 4 0 0 1-4 4h-3"/><path class="f" d="M13 15c0-4 3-6 6-5 1-3 6-4 8-1 3-1 5 2 4 6z"/><path d="M18 22v12M23 22v12M28 22v12"/>',
    "still": '<path d="M14 40V24a10 10 0 0 1 20 0v16z"/><path d="M24 14V8h8l6 6v8"/><path d="M38 22v10h4"/><path class="f" d="M14 32h20v8H14z"/>',
    "cider": '<path d="M24 14c-6-4-14 0-14 9 0 10 7 18 14 16 7 2 14-6 14-16 0-9-8-13-14-9z"/><path d="M24 14c0-4 2-7 5-8"/><path class="f" d="M24 14c-3-3-5-4-8-4 1 3 4 5 8 4z"/>',
    "wine": '<path d="M16 7h16c1 9-1 17-8 18-7-1-9-9-8-18z"/><path class="f" d="M16.4 13h15.2c-.2 6-2.6 10-7.6 10.6-5-.6-7.4-4.6-7.6-10.6z"/><path d="M24 25v13M17 41h14"/>',
    "bake": '<path d="M8 30c0-9 7-16 16-16s16 7 16 16z"/><path d="M6 30h36v4a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z"/><circle class="f" cx="18" cy="24" r="2.4"/><circle class="f" cx="27" cy="21" r="2.4"/><circle class="f" cx="31" cy="27" r="2.4"/>',
    "cup": '<path d="M13 16h22l-3 24H16z"/><path d="M11 16h26"/><path d="M27 16l4-10"/><path class="f" d="M14.3 26h19.4l-1.7 14H16z"/>',
    "icecream": '<path d="M16 24l8 18 8-18"/><path d="M14 22a10 10 0 0 1 20 0z"/><circle class="f" cx="24" cy="14" r="7"/>',
    "cocktail": '<path d="M9 9h30L24 26z"/><path d="M24 26v14M17 40h14"/><path class="f" d="M14 14h20l-10 11z"/><circle cx="34" cy="9" r="4"/>',
    "pan": '<path d="M6 24h26a0 0 0 0 1 0 0v4a8 8 0 0 1-8 8H14a8 8 0 0 1-8-8z"/><path d="M32 26h10"/><circle class="f" cx="15" cy="20" r="3"/><circle class="f" cx="23" cy="19" r="3"/><path d="M14 12c0-2 2-3 2-5M22 12c0-2 2-3 2-5"/>',
    "jug": '<path d="M16 8h12v6l6 6v18a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4V20l6-6z"/><path d="M34 22h3a3 3 0 0 1 3 3v6a3 3 0 0 1-3 3h-3"/><path class="f" d="M10 26h24v12a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4z"/>',
    "snow": '<path d="M24 6v36M8.4 15l31.2 18M8.4 33l31.2-18"/><path d="M19 9l5 4 5-4M19 39l5-4 5 4"/><circle class="f" cx="24" cy="24" r="4"/>',
    "jar": '<path d="M15 8h18v5H15z"/><path d="M13 13h22v24a5 5 0 0 1-5 5H18a5 5 0 0 1-5-5z"/><path class="f" d="M13 24h22v13a5 5 0 0 1-5 5H18a5 5 0 0 1-5-5z"/>',
    "bottle": '<path d="M20 6h8v8l4 6v20a3 3 0 0 1-3 3H19a3 3 0 0 1-3-3V20l4-6z"/><path class="f" d="M16 26h16v10H16z"/>',
    "form": '<rect x="10" y="7" width="28" height="34" rx="3"/><path d="M16 15h16M16 22h16M16 29h9"/><circle class="f" cx="32" cy="33" r="4"/>',
}


def icon(key, size=48, label=None):
    body = _ICONS[key]
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="icon" viewBox="0 0 48 48" width="{size}" height="{size}" {aria} '
            f'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def leaf_path(cx, cy, R, rot=0.0, teeth=22):
    """A Black Currant leaf: three main lobes (plus two small basal ones), toothed edge, notched base.
    (cx, cy) is where the stalk meets the blade; the leaf points along angle rot (radians, 0 = up)."""
    pts = []
    n = 220
    for k in range(n + 1):
        t = -math.pi * 0.93 + (2 * math.pi * 0.93) * k / n          # sweep round, leaving a notch at the base
        a = abs(t)
        lobes = 0.58 + 0.42 * (abs(math.cos(1.5 * t)) ** 0.9)         # three lobes: tip and two sides
        basal = 0.86 if a > 2.2 else 1.0                               # small basal lobes
        tooth = 0.045 * (1 if (k * teeth // n) % 2 else -0.4)          # saw-toothed margin
        r = R * lobes * basal * (1 + tooth) * (0.25 + 0.75 * min(1, (math.pi - a) / 0.5))
        x, y = r * math.sin(t), -r * math.cos(t) * 0.95
        xr = x * math.cos(rot) - y * math.sin(rot)
        yr = x * math.sin(rot) + y * math.cos(rot)
        pts.append((cx + xr, cy + yr))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    veins = []
    for ang in (0, -1.05, 1.05, -2.1, 2.1):
        L = R * (0.92 if ang == 0 else 0.72 if abs(ang) < 2 else 0.45)
        x, y = L * math.sin(ang), -L * math.cos(ang)
        xr = x * math.cos(rot) - y * math.sin(rot); yr = x * math.sin(rot) + y * math.cos(rot)
        veins.append(f"M{cx:.1f} {cy:.1f} L{cx + xr:.1f} {cy + yr:.1f}")
    return d, " ".join(veins)


# ------------------------------------------------------------------ hero: a strig of Black Currants
def _berry(cx, cy, r, i):
    """One berry: dark body, bloom sheen, a highlight, and the dried calyx at the tip."""
    calyx = []
    for k in range(5):
        a = math.radians(90 + k * 72)
        x2, y2 = cx + math.cos(a) * r * 0.32, cy + r * 0.86 + math.sin(a) * r * 0.32
        calyx.append(f'M{cx:.1f} {cy + r * 0.86:.1f} L{x2:.1f} {y2:.1f}')
    return (f'<g class="berry" style="--i:{i}">'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#bc-body)"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#bc-bloom)"/>'
            f'<ellipse cx="{cx - r * 0.38:.1f}" cy="{cy - r * 0.42:.1f}" rx="{r * 0.2:.1f}" ry="{r * 0.12:.1f}" '
            f'transform="rotate(-35 {cx - r * 0.38:.1f} {cy - r * 0.42:.1f})" fill="#fff" opacity=".55"/>'
            f'<path d="{" ".join(calyx)}" stroke="#5b4a3a" stroke-width="1.6" stroke-linecap="round"/>'
            f'</g>')


def strig():
    """The hero illustration: a hanging strig of Black Currants with a lobed leaf."""
    # Stem path: from the top-left, arcing down to the right.
    stem = "M70 40 C 150 60, 230 120, 262 210 C 290 290, 300 370, 330 470"
    # Berry positions along the strig (pedicel start on stem -> berry centre), largest first.
    berries = [
        ((150, 66), (128, 128), 40), ((205, 98), (214, 160), 37), ((243, 160), (190, 220), 35),
        ((258, 205), (300, 240), 33), ((272, 262), (236, 300), 31), ((284, 318), (322, 336), 28),
        ((292, 370), (270, 392), 25), ((303, 416), (330, 428), 22), ((324, 462), (318, 488), 19),
    ]
    pedicels, bodies = [], []
    for i, ((sx, sy), (bx, by), r) in enumerate(berries):
        pedicels.append(f'<path d="M{sx} {sy} Q {(sx + bx) / 2 + 8} {(sy + by) / 2 - 10} {bx} {by - r + 2}" class="pedicel"/>')
        bodies.append(_berry(bx, by, r, i))
    leaf, veins = leaf_path(400, 178, 112, rot=0.62)
    leaf_stalk = "M262 205 C 300 200, 350 196, 400 178"
    return f'''<svg class="strig" viewBox="0 0 540 540" role="img" aria-labelledby="strig-t">
<title id="strig-t">A hanging strig of ripe Black Currants with a leaf</title>
<defs>
  <radialGradient id="bc-body" cx="38%" cy="32%" r="75%">
    <stop offset="0" stop-color="#4b2a52"/><stop offset=".55" stop-color="#22102a"/><stop offset="1" stop-color="#0f0612"/>
  </radialGradient>
  <radialGradient id="bc-bloom" cx="30%" cy="25%" r="60%">
    <stop offset="0" stop-color="#cbbfd8" stop-opacity=".55"/><stop offset=".6" stop-color="#cbbfd8" stop-opacity=".08"/><stop offset="1" stop-color="#cbbfd8" stop-opacity="0"/>
  </radialGradient>
</defs>
<path d="{leaf_stalk}" class="stem thin"/>
<path d="{leaf}" class="leaf-shape"/>
<path d="{veins}" class="leaf-vein"/>
<g class="sway">
<path d="{stem}" class="stem"/>
{"".join(pedicels)}
{"".join(bodies)}
</g>
</svg>'''


# ------------------------------------------------------------------ diagram: blister rust life cycle
def rust_cycle():
    steps = [
        ("1", "Spring", "Blisters on infected pine bark release spores. Wind can carry them a long way to currant and gooseberry leaves."),
        ("2", "Summer", "Orange pustules form under the leaves. Their spores spread the rust from bush to bush."),
        ("3", "Late summer and fall", "The leaves produce a fragile spore that can only infect pine. It travels a short distance, onto nearby needles."),
        ("4", "The next years", "The fungus grows from the needle into the bark and forms a canker, which blisters and starts the cycle again."),
    ]
    pine = ('<g class="rc-pine"><path d="M120 60 L72 140 H98 L56 214 H86 L40 296 H200 L154 214 H184 L142 140 H168 Z"/>'
            '<rect x="111" y="296" width="18" height="44"/><ellipse class="rc-canker" cx="120" cy="318" rx="12" ry="7"/></g>')
    lp, lv = leaf_path(540, 232, 96, rot=0.0)
    leaf = (f'<g class="rc-leaf"><path d="{lp}"/>'
            f'<path class="rc-vein" d="{lv}"/>'
            '<circle class="rc-pustule" cx="520" cy="176" r="5"/><circle class="rc-pustule" cx="560" cy="160" r="4"/><circle class="rc-pustule" cx="548" cy="196" r="4.5"/>'
            '<path d="M532 240 C 530 270, 520 300, 500 330" class="rc-stem"/>'
            '<circle class="rc-berry" cx="506" cy="300" r="11"/><circle class="rc-berry" cx="524" cy="282" r="10"/><circle class="rc-berry" cx="494" cy="326" r="9"/></g>')
    arrows = ('<path class="rc-arrow a1" d="M190 110 C 290 40, 380 50, 452 112" marker-end="url(#rc-head)"/>'
              '<path class="rc-arrow a2" d="M600 210 C 640 250, 630 300, 590 320 C 560 334, 540 320, 560 290" marker-end="url(#rc-head)"/>'
              '<path class="rc-arrow a3" d="M470 236 C 380 330, 280 330, 196 250" marker-end="url(#rc-head)"/>'
              '<path class="rc-arrow a4" d="M110 350 C 60 380, 30 330, 70 300" marker-end="url(#rc-head)"/>')
    nodes = ('<g class="rc-node n1"><circle cx="320" cy="58" r="17"/><text x="320" y="64">1</text></g>'
             '<g class="rc-node n2"><circle cx="640" cy="262" r="17"/><text x="640" y="268">2</text></g>'
             '<g class="rc-node n3"><circle cx="330" cy="310" r="17"/><text x="330" y="316">3</text></g>'
             '<g class="rc-node n4"><circle cx="40" cy="352" r="17"/><text x="40" y="358">4</text></g>')
    labels = ('<text class="rc-label" x="120" y="372">Five-needle pine</text>'
              '<text class="rc-label" x="540" y="372">Currant or gooseberry</text>'
              '<text class="rc-note" x="320" y="34">long distance</text>'
              '<text class="rc-note" x="330" y="350">short distance only</text>')
    items = "".join(f'<li data-step="{n}"><button type="button" data-go="{n}" aria-pressed="false"><b>{n}</b><span><strong>{t}.</strong> {d}</span></button></li>'
                    for n, t, d in steps)
    return f'''<figure class="diagram rust" data-step="0">
<svg viewBox="0 0 680 390" role="img" aria-labelledby="rc-t rc-d">
<title id="rc-t">The life cycle of white pine blister rust</title>
<desc id="rc-d">{" ".join(f"{n}. {t}: {d}" for n, t, d in steps)}</desc>
<defs><marker id="rc-head" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="rc-headfill"/></marker></defs>
{pine}{leaf}{arrows}{nodes}{labels}
</svg>
<ol class="rc-steps">{items}</ol>
<figcaption>The rust cannot jump from pine to pine. Every infection of a pine starts on a currant or gooseberry leaf. <button type="button" class="linkish" data-play>Play the cycle</button></figcaption>
</figure>'''


# ------------------------------------------------------------------ diagram: anthocyanin color by pH
PH_SWATCHES = [
    (2.5, "#b3123f", "Lemonade"), (3.2, "#a2154f", "Sour beer, fruit juice"), (3.6, "#8f1a5e", "Cider, wine"),
    (4.5, "#76246c", "Yogurt"), (6.7, "#5a2f78", "Milk, ice cream base"), (7.5, "#46437c", "Batter with baking soda"),
    (8.2, "#3f6170", "Strongly alkaline"),
]


def ph_strip():
    sw = "".join(f'<li style="--c:{c}"><span class="sw"></span><b>pH {p}</b><span>{lab}</span></li>' for p, c, lab in PH_SWATCHES)
    return f'''<figure class="diagram ph">
<ol class="ph-strip" aria-label="How Black Currant color shifts from acidic to alkaline">{sw}</ol>
<figcaption>An illustration of how anthocyanin color shifts with pH. The pH values are typical, and real colors depend on concentration, sugar, heat and storage.</figcaption>
</figure>'''


# ------------------------------------------------------------------ map: state rules on currant plants
def us_map(states_json, rules, status_label):
    """Albers USA map with states coloured by rule status. Listed states are clickable buttons."""
    paths = []
    for st in states_json["states"]:
        name = st["name"]
        rule = rules.get(name)
        status = rule[0] if rule else "none"
        attrs = f'class="st st-{status}" data-state="{name}"'
        if rule:
            attrs += f' tabindex="0" role="button" aria-label="{name}: {status_label[status]}"'
        paths.append(f'<path {attrs} d="{st["d"]}"><title>{name}</title></path>')
    fx, fy = states_json["farm"]
    pin = (f'<g class="farm-pin" aria-hidden="true"><circle cx="{fx}" cy="{fy}" r="7"/><circle cx="{fx}" cy="{fy}" r="2.6" class="dot"/>'
           f'<text x="{fx - 12}" y="{fy + 26}">Walnut Grove Farm</text></g>')
    return (f'<svg class="usmap" viewBox="0 0 975 610" role="group" aria-label="Map of US states with rules on currant plants">'
            f'{"".join(paths)}{pin}</svg>')
