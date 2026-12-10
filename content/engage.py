"""Copy for the 'What are you making?' finder on the home page.
(id, the job in the buyer's words, business type for the form, ingredient slug, why)."""

FINDER = [
    ("sour", "A fruited sour, gose or saison", "brewery", "frozen-black-currants",
     "Whole frozen berries added in secondary give the most aroma and a vivid magenta color in an acidic beer. Freezing has already broken the cells, so they give up juice quickly."),
    ("stout", "A stout, porter or big beer", "brewery", "black-currant-concentrate",
     "A 5:1 concentrate adds Black Currant flavor and color with very little extra volume, so the beer isn't diluted. Dose bench samples, then scale."),
    ("cassis", "Cassis, a liqueur or a gin", "distillery", "frozen-black-currants",
     "Frozen berries macerate well in spirit because freezing has opened the fruit. Concentrate helps you hit the same fruit level batch after batch."),
    ("cider", "A hard cider or a mead", "cidery_meadery", "black-currant-concentrate",
     "Concentrate gives consistent color and acidity across batches, and adds the tannin and structure a honey base lacks."),
    ("bake", "Scones, muffins or pies", "bakery", "frozen-black-currants",
     "Frozen Black Currants bake much like blueberries, with a tarter, darker result. Fold them in frozen to limit color bleed."),
    ("syrup", "A house syrup or lemonade", "cafe", "black-currant-concentrate",
     "No added sugar, so you set the sweetness. One jug covers syrups, lemonades, sodas and smoothies."),
    ("pour", "Something ready to pour", "cafe", "black-currant-nectar",
     "Nectar is made with concentrate and lightly sweetened, ready for a café fridge, a shandy or a zero-proof drink."),
    ("filling", "A pastry filling or cheese board", "bakery", "black-currant-preserves",
     "100% fruit with no added sugar, and naturally rich in pectin, so it holds its shape in pastry."),
    ("barrel", "A barrel-aged or dry-hopped beer", "brewery", "dried-black-currants",
     "Dried Black Currants extract slowly, which suits long barrel aging and dry additions."),
    ("light", "A lighter, pink fruit note", "brewery", "frozen-red-currants",
     "Red Currants bring a clean, bright tartness and a pink color, for rosé ales and lighter sours."),
]

# Myth or fact cards on the home page: (claim, verdict, explanation, link, link label).
MYTHS = [
    ("The \"currants\" in the baking aisle are Black Currants.", "Myth",
     "Those are Zante currants: small dried grapes. The name comes from Corinth, the Greek port that shipped them.",
     "/science/black-currants-vs-zante-currants/", "Black Currants vs. Zante currants"),
    ("Congress passed a law banning Black Currants.", "Myth",
     "The federal ban, usually dated to 1911, worked through plant quarantine rules codified under the Plant Quarantine Act of 1912, not a law aimed at the berry.",
     "/history/the-black-currant-ban/", "The Black Currant ban"),
    ("White pine blister rust spreads from pine to pine.", "Myth",
     "It can't. Every pine infection starts on a currant or gooseberry leaf, which is why currants were targeted.",
     "/history/white-pine-blister-rust/", "How the rust's life cycle works"),
    ("Per 100 g, Black Currants have more vitamin C than oranges.", "Fact",
     "The USDA lists 181 mg for raw Black Currants and 53.2 mg for raw oranges.",
     "/science/black-currant-nutrition/", "Black Currant nutrition"),
    ("You can grow Black Currants anywhere in the US.", "Myth",
     "Several states still prohibit Black Currant plants or limit which varieties can be planted.",
     "/history/where-black-currants-are-restricted/", "Where they're restricted"),
    ("Freezing changes how Black Currants smell.", "Fact",
     "Frozen storage sharply lowers the green, leafy aroma compounds and shifts the aroma toward resinous terpenes.",
     "/science/flavor-and-aroma/", "Flavor and aroma"),
]
