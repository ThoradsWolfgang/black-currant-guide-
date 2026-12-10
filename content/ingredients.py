"""Ingredient formats CurrantC sells to businesses. Facts come from CurrantC's product data
(Shopify) and the approved facts in the Agency-OS client config. Never add prices, minimums,
lead times or sample ship dates. Each page leads with what the format is and how it's used,
and sends buying intent to the product page on currantc.com.
"""

SHOP = "https://www.currantc.com"
INGREDIENT_SALES = SHOP + "/collections/ingredient-customers-collection"

INGREDIENTS = [
    {
        "slug": "black-currant-concentrate",
        "name": "Black Currant Concentrate (5:1)",
        "h1": "Black Currant concentrate",
        "tagline": "Pure Black Currant juice with most of the water removed. The easiest format to dose.",
        "title": "Black Currant concentrate: what 5:1 means and how to use it",
        "description": "What 5:1 Black Currant concentrate is, how to dose and reconstitute it, and how brewers, distillers and cafés use it. No added sugar or preservatives.",
        "lede": "Black Currant concentrate is 100% Black Currant juice with the water removed at a ratio of 5:1. Nothing is added: no sugar and no preservatives.",
        "photo": "berries_bowl",
        "icon": "jug",
        "shop": SHOP + "/products/all-natural-black-currant-concentrate",
        "facts": [
            ("What it is", "100% Black Currant juice, water removed (5:1)"),
            ("Added", "No sugar, no preservatives"),
            ("Sizes", "8 oz sample, 32 oz jar, 10 lb jug, 50 lb commercial"),
            ("Shipping", "Ships frozen"),
        ],
        "uses": ["brewing", "cassis-and-liqueurs", "cider-and-mead", "cafes-and-juice-bars", "cocktails-and-bars", "savory-cooking"],
        "body": """
<h2>What 5:1 means</h2>
<p>Five volumes of juice are reduced to about one volume of concentrate. Adding roughly four parts water to one part concentrate brings it back close to single-strength juice. Most professional users don't reconstitute it at all: they dose the concentrate directly, because it adds flavor and color with very little volume.</p>

<h2>Where it works best</h2>
<ul>
<li><b>Stouts, porters and high-gravity beers</b>, where you want Black Currant flavor without diluting the beer.</li>
<li><b>Syrups, lemonades, sodas and cocktails</b>, because it has no added sugar and you set the sweetness.</li>
<li><b>Cider, mead and RTD drinks</b>, where consistent dosing from batch to batch matters.</li>
<li><b>Glazes, dressings and sauces</b> in the kitchen.</li>
</ul>

<h2>Dosing</h2>
<p>Concentrate is intense, so build recipes with bench trials. Add measured amounts to samples of your base, taste and compare, then scale the winning ratio to the full batch. Record the ratio so production batches match.</p>
""",
        "faqs": [
            ("Does Black Currant concentrate have added sugar?",
             "No. It is 100% Black Currant juice with the water removed, with no added sugar and no preservatives."),
            ("How do I reconstitute Black Currant concentrate?",
             "Roughly one part concentrate to four parts water gives something close to single-strength juice. Most brewers and bartenders dose it straight instead."),
            ("What sizes does it come in?",
             "An 8 oz sample, a 32 oz jar, a 10 lb jug and a 50 lb commercial size."),
        ],
    },
    {
        "slug": "frozen-black-currants",
        "name": "Frozen Black Currants (IQF)",
        "h1": "Frozen Black Currants",
        "tagline": "Whole berries, individually quick frozen and de-stemmed. The working format for brewers and bakers.",
        "title": "Frozen Black Currants (IQF): uses for brewing and baking",
        "description": "IQF frozen Black Currants, de-stemmed, in 5, 25 and 50 lb packs: how brewers, winemakers and bakers use them, and why freezing helps extraction.",
        "lede": "Frozen Black Currants are whole berries, de-stemmed and individually quick frozen (IQF), so they stay loose instead of freezing into a block.",
        "photo": "frozen",
        "icon": "snow",
        "shop": SHOP + "/products/frozen-black-currants",
        "facts": [
            ("What it is", "Whole Black Currants, IQF, de-stemmed"),
            ("Sizes", "5 lb, 25 lb, 50 lb"),
            ("Shipping", "Frozen product ships Mondays via FedEx"),
        ],
        "uses": ["brewing", "cider-and-mead", "winemaking", "cassis-and-liqueurs", "baking-and-pastry", "ice-cream-and-sorbet"],
        "body": """
<h2>Why frozen</h2>
<p>Black Currants have a short harvest, so frozen fruit is how they reach kitchens and brewhouses year-round. Freezing also helps in production: ice crystals rupture the fruit's cells, so the berries release juice, color and flavor readily when they thaw in beer, wine, spirit or batter.</p>
<p>Freezing changes the aroma a little. Research on Black Currant volatiles found that frozen storage lowers the green, leafy notes and shifts the aroma toward resinous terpenes. See <a href="/science/flavor-and-aroma/">flavor and aroma</a>.</p>

<h2>Where it works best</h2>
<ul>
<li><b>Fruited sours, saisons and fruited ales</b>, added in secondary.</li>
<li><b>Fruit wine, mead and cider</b>, in primary or secondary.</li>
<li><b>Maceration</b> for cassis and fruit liqueurs.</li>
<li><b>Baking</b>: muffins, scones, clafoutis and pies, folded in frozen.</li>
<li><b>Purées and sorbets</b>, strained to remove the seeds.</li>
</ul>
[[calculator]]
""",
        "faqs": [
            ("What does IQF mean?",
             "Individually quick frozen: the berries are frozen separately, so they pour loose instead of setting into a solid block."),
            ("Do I need to thaw frozen Black Currants before brewing?",
             "Many brewers add them frozen or partly thawed to secondary. Plan headspace, because the fruit and the refermentation it triggers take up volume."),
            ("What sizes are available?",
             "5 lb, 25 lb and 50 lb."),
        ],
    },
    {
        "slug": "frozen-red-currants",
        "name": "Frozen Red Currants (IQF)",
        "h1": "Frozen Red Currants",
        "tagline": "Bright, translucent, sharply tart. For lighter beers, garnish and color.",
        "title": "Frozen Red Currants (IQF) for brewing and pastry",
        "description": "IQF frozen Red Currants, de-stemmed, in 5, 25 and 50 lb packs, for rosé ales, light sours, lambic-style beers and pastry garnish.",
        "lede": "Frozen Red Currants are de-stemmed and individually quick frozen. They bring a clean, bright tartness and a pink-to-red color rather than the depth of Black Currant.",
        "photo": "red_currants",
        "icon": "snow",
        "shop": SHOP + "/products/frozen-red-currants-de-stemmed",
        "facts": [
            ("What it is", "Whole Red Currants, IQF, de-stemmed"),
            ("Sizes", "5 lb, 25 lb, 50 lb"),
            ("Shipping", "Frozen product ships Mondays via FedEx"),
            ("Note", "Concentrate is made from Black Currants only"),
        ],
        "uses": ["brewing", "baking-and-pastry", "cocktails-and-bars"],
        "body": """
<h2>Where it works best</h2>
<ul>
<li><b>Rosé ales, light sours and lambic-style beers</b>, where a bright fruit note and a pink color matter more than depth.</li>
<li><b>Pastry garnish and glazes</b>, where translucent red berries look striking.</li>
<li><b>Sauces and jellies</b>, the classic Red Currant use.</li>
</ul>
<p>Red Currants are the same genus as Black Currants but a different species, with less aroma and less vitamin C. See <a href="/science/red-white-and-black-currants/">red, white and Black Currants</a>.</p>
""",
        "faqs": [
            ("Is there a Red Currant concentrate?",
             "No. CurrantC™ makes concentrate from Black Currants only. Red Currants are sold frozen."),
            ("What are Red Currants used for in brewing?",
             "Lighter sours, rosé-style ales and lambic-style beers, for brightness and a pink color."),
        ],
    },
    {
        "slug": "dried-black-currants",
        "name": "Dried Black Currants",
        "h1": "Dried Black Currants",
        "tagline": "True Black Currants, dried and sweetened with grape juice. Not the Zante 'currants' in the baking aisle.",
        "title": "Dried Black Currants: uses, and how they differ from Zante",
        "description": "Dried Black Currants sweetened with grape juice, from 4 oz to 10 lb: uses in baking, granola, barrel aging and salads, and how they differ from Zante currants.",
        "lede": "These are real Black Currants, dried and sweetened with grape juice rather than white sugar. They are tart, chewy and much more intense than raisins or Zante currants.",
        "photo": "dried",
        "icon": "seed",
        "shop": SHOP + "/products/dried-black-currants",
        "facts": [
            ("What it is", "Dried Black Currants"),
            ("Sweetened with", "Grape juice, no white sugar"),
            ("Sizes", "4 oz, 8 oz, 1 lb, 5 lb, 10 lb"),
        ],
        "uses": ["brewing", "baking-and-pastry", "savory-cooking", "cassis-and-liqueurs"],
        "body": """
<h2>Not Zante currants</h2>
<p>Most "currants" sold dried in American stores are Zante currants, which are small dried grapes. Dried Black Currants are a different fruit, with far more tartness and depth. See <a href="/science/black-currants-vs-zante-currants/">Black Currants vs. Zante currants</a>.</p>

<h2>Where it works best</h2>
<ul>
<li><b>Barrel aging and dry additions</b> in beer and spirits, for slow extraction.</li>
<li><b>Scones, breads, cookies and granola</b>.</li>
<li><b>Salads, grain bowls and cheese boards</b>.</li>
</ul>
<p>Because they are sweetened with grape juice, dried Black Currants aren't a no-sugar-added product. Check the label for the nutrition panel.</p>
""",
        "faqs": [
            ("Are dried Black Currants the same as Zante currants?",
             "No. Zante currants are dried grapes. Dried Black Currants are the dried berries of the Black Currant shrub."),
            ("Are CurrantC™'s dried Black Currants sweetened?",
             "Yes, with grape juice rather than white sugar."),
        ],
    },
    {
        "slug": "black-currant-preserves",
        "name": "No Sugar Added Black Currant Preserves",
        "h1": "Black Currant preserves",
        "tagline": "100% fruit preserves with no sugar added. For fillings, boards and shelves.",
        "title": "No-sugar-added Black Currant preserves for bakeries and cafés",
        "description": "No-sugar-added Black Currant preserves made with 100% fruit: uses in pastry fillings, cheese boards, glazes and retail shelves.",
        "lede": "No Sugar Added Black Currant Preserves are made with 100% fruit. Black Currants are naturally rich in pectin, which helps them set into a thick, spreadable preserve.",
        "photo": "jam_jar",
        "icon": "jar",
        "shop": SHOP + "/products/black-currant-preserves-no-sugar-added",
        "facts": [
            ("What it is", "Black Currant preserves, 100% fruit"),
            ("Added", "No sugar added"),
            ("Size", "About 12 oz jar"),
        ],
        "uses": ["baking-and-pastry", "savory-cooking", "cafes-and-juice-bars", "ice-cream-and-sorbet"],
        "body": """
<h2>Where it works best</h2>
<ul>
<li><b>Pastry</b>: thumbprints, Linzer cookies, tarts, cake layers and croissant fillings.</li>
<li><b>Cheese boards</b>, beside aged cheddar, blue and goat cheese.</li>
<li><b>Glazes and pan sauces</b> for duck, lamb and pork.</li>
<li><b>Ice cream ripples</b> and parfaits.</li>
<li><b>Retail shelves</b> in cafés, farm stores and specialty food shops.</li>
</ul>
""",
        "faqs": [
            ("Do the preserves contain added sugar?",
             "No. They are made with 100% fruit and no added sugar."),
        ],
    },
    {
        "slug": "black-currant-nectar",
        "name": "Black Currant Nectar",
        "h1": "Black Currant nectar",
        "tagline": "Ready to drink, made with concentrate and lightly sweetened.",
        "title": "Black Currant nectar: ready-to-drink juice for cafés and bars",
        "description": "Black Currant nectar in 16 oz bottles, made with concentrate and lightly sweetened, for café fridges, taproom cocktails, shandies and zero-proof drinks.",
        "lede": "Black Currant Nectar is a ready-to-drink juice made with Black Currant concentrate and lightly sweetened. It comes in 16 oz bottles.",
        "photo": "smoothie",
        "icon": "bottle",
        "shop": SHOP + "/products/100-all-natural-black-currant-nectar",
        "facts": [
            ("What it is", "Black Currant juice drink made with concentrate"),
            ("Sweetness", "Lightly sweetened"),
            ("Packs", "6- or 12-packs of 16 oz bottles"),
        ],
        "uses": ["cafes-and-juice-bars", "cocktails-and-bars"],
        "body": """
<h2>Where it works best</h2>
<ul>
<li><b>Café and retail fridges</b>, as a grab-and-go drink.</li>
<li><b>Taproom cocktails and shandies</b>, mixed with beer or spirits.</li>
<li><b>Spritzers and zero-proof drinks</b>, topped with soda water and citrus.</li>
</ul>
<p>If you want to control sweetness yourself, use <a href="/ingredients/black-currant-concentrate/">concentrate</a> instead.</p>
""",
        "faqs": [
            ("Is Black Currant nectar sweetened?",
             "Yes, lightly. It is made with Black Currant concentrate."),
        ],
    },
]
