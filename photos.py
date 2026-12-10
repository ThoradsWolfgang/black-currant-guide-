"""Photography for the Black Currant Guide.

All photos are from Unsplash, under the Unsplash License (free for commercial use, no
permission needed), served from Unsplash's servers at responsive sizes. They show the
fruit or the way it is used. None of them shows CurrantC's farm or products, and the alt
text says only what is actually in the frame. Swap in real farm and product photos
(after Greg Quinn's approval) by changing the IDs here or pointing url() at local files.
"""

PHOTOS = {
    "berries_table": ("1649966434631-7f8b680560d2", "Black Currants on a weathered wooden table"),
    "berries_heap": ("1629568574216-0e73e2d45b57", "A heap of dark round berries in close-up"),
    "bush_ripening": ("1749558160105-97f6f9d382b1", "Black Currants ripening on the bush, a few still red"),
    "bush_bright": ("1753139897329-17d8df7afb18", "Black Currants hanging among green leaves"),
    "bush_shade": ("1751828375066-330755b638ed", "Strings of Black Currants on a leafy branch"),
    "berries_bowl": ("1657560573660-f9f6757718ed", "Dark berries in a metal bowl"),
    "red_currants": ("1784236092082-ce70db9a3ec0", "Clusters of Red Currants on a green bush"),
    "jam_jar": ("1633084426862-3a8c25aa7ce5", "A jar of dark berry jam with a wooden spoon"),
    "cocktail_coupe": ("1563223771-5fe4038fbfc9", "A purple cocktail in a coupe glass with a blackberry garnish"),
    "cocktail_rocks": ("1766232622903-0610f0ef8619", "A red cocktail over ice with a berry garnish, seen from above"),
    "stills": ("1765989431827-99068486f4d8", "Two copper pot stills in a distillery"),
    "scones": ("1783374950121-4e58b6b7a839", "Iced berry scones on a cooling rack"),
    "smoothie": ("1643470758221-45463a3d210a", "A purple smoothie in a glass jar"),
    "sorbet": ("1783803522392-cc9503471c7d", "A scoop of deep pink sorbet in a white bowl"),
    "plated": ("1774921677530-9031f1ea00ec", "A plated restaurant dish with a red fruit sauce"),
    "white_pine": ("1662867818073-05b45db3678e", "A tall pine tree above the edge of a forest"),
    "pine_branch": ("1775550596753-bdff4b956ca2", "Pine branches with small cones against the sky"),
    "frozen": ("1438907046657-4ae137eb8c5e", "Frosted frozen berries"),
    "dried": ("1590785069874-a283f2c8d420", "Dark dried berries in a brass bowl"),
    "grapes_harvest": ("1602170284347-f9c28856f149", "Hands cutting a bunch of dark grapes from the vine"),
    "farm_aerial": ("1602524682848-a58eb73eaeb9", "A red farmhouse among autumn woods, seen from above"),
    "lemonade": ("1595981266686-0cf387d0a608", "Glasses of red fruit lemonade with thyme and lemon"),
    "ledger": ("1760307837453-ce60cb209e52", "An old ledger with handwritten pages"),
    "blueberries": ("1594002348772-bc0cb57ade8b", "Fresh blueberries in close-up"),
    "oranges": ("1611080626919-7cf5a9dbab5b", "A pile of oranges in sunlight"),
    "beer_tanks": ("1758978911880-5e50cf2c9988", "Stainless steel fermentation tanks lining a brewery corridor"),
    "beer_glass": ("1623937228271-992646fb0fba", "A hand holding a freshly poured glass of beer"),
    "wine_cellar": ("1701622669938-fa4e09a1f1fe", "Oak wine barrels in a vaulted cellar"),
    "wine_barrels": ("1643087448435-72f70bd4ce88", "Wine barrels stacked along a cellar aisle"),
    "microscope": ("1639772823907-a716be4bdecc", "A gloved hand adjusting a laboratory microscope"),
}

_WIDTHS = (480, 800, 1200, 1800)


def url(key, w, h=None, q=70):
    pid = PHOTOS[key][0]
    size = f"&w={w}" + (f"&h={h}" if h else "")
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&crop=entropy&q={q}{size}"


def img(key, ratio=(4, 3), sizes="100vw", cls="", eager=False, alt=None, widths=_WIDTHS):
    """Responsive <img> for a photo key. ratio is width:height."""
    rw, rh = ratio
    srcset = ", ".join(f"{url(key, w, round(w * rh / rw))} {w}w" for w in widths)
    w0 = widths[1] if len(widths) > 1 else widths[0]
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    alt = PHOTOS[key][1] if alt is None else alt
    cls_attr = f' class="{cls}"' if cls else ""
    return (f'<img{cls_attr} src="{url(key, w0, round(w0 * rh / rw))}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w0}" height="{round(w0 * rh / rw)}" alt="{alt}" {load}>')
