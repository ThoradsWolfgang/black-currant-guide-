"""How Black Currants are used, by trade. B2B-first, but written so a home cook can follow.

Rules: no prices, minimums or lead times; name only Montezuma Winery and Current Cassis as
customers; dosing figures come from cited brewing literature and are framed as starting points.
"""

USES = [
    {
        "slug": "brewing",
        "name": "Brewing",
        "short": "Fruited sours, saisons, stouts and barrel-aged beers.",
        "title": "Brewing with Black Currants: formats, dosing and timing",
        "description": "How brewers use Black Currant concentrate, frozen berries and dried currants in sours, saisons, stouts and barrel-aged beers, with dosing starting points.",
        "lede": "Black Currant is one of the most assertive fruits a brewer can use: tart, deeply colored and aromatic enough to stand up to roast, oak and wild yeast.",
        "photo": "beer_tanks",
        "icon": "beer",
        "ingredients": ["frozen-black-currants", "black-currant-concentrate", "dried-black-currants", "frozen-red-currants"],
        "body": """
<h2>Choosing a format</h2>
<ul>
<li><b>Frozen whole berries</b> for fruited sours, goses, Berliner weisse, saisons and fruited ales. Freezing ruptures the cells, so the berries give up juice and color readily on contact with beer.</li>
<li><b>Concentrate</b> for stouts, porters and high-gravity beers, and whenever you want easy, repeatable dosing. A 5:1 concentrate adds flavor and color with little extra volume, and it's simple to scale from a bench trial.</li>
<li><b>Dried Black Currants</b> for barrel aging and dry additions, where you want slow extraction and some sweetness.</li>
<li><b>Frozen Red Currants</b> for lighter sours, rosé-style ales and lambic-style beers that need brightness and a pink color more than depth.</li>
</ul>

<h2>How much fruit</h2>
<p>Published brewing guides give wide ranges because fruits differ so much in intensity. The Homebrewers Association's chart, from <i>Zymurgy</i>, lists 0.25–2 pounds per gallon for strong fruits such as raspberries, and <i>Brew Your Own</i> suggests starting around half a pound per gallon for strongly flavored fruit. Black Currant belongs at the intense end, so start low and adjust. For concentrate, run bench trials: dose measured amounts into samples of the finished beer, taste, then scale to the batch.</p>
[[calculator]]

<h2>When to add it</h2>
<p>Adding fruit after primary fermentation, once the beer has finished, keeps the most fruit aroma. Earlier additions ferment more of the fruit sugar and give a drier, more integrated result. In mixed-fermentation and barrel programs, many brewers add fruit after the base beer has matured. Plan headspace for whole fruit and for the refermentation it triggers.</p>

<h2>Color and acidity</h2>
<p>Black Currant's color comes from anthocyanins, which stay vivid magenta in acidic beers and turn more purple in less acidic ones. Long warm aging and oxygen fade them toward brick red. More on the <a href="/science/anthocyanins-and-color/">color chemistry page</a>.</p>

<h2>Why now</h2>
<p>McCormick named Black Currant its 2026 Flavor of the Year, and drinkers are seeing it on menus. Brewers usually lock their spring and summer fruited releases over the winter, which is when a sample is most useful.</p>
""",
        "faqs": [
            ("How much Black Currant should I add to beer?",
             "Published guides suggest roughly 0.25–2 pounds of fruit per gallon for intense fruits, with about half a pound per gallon as a starting point. Black Currant is intense, so start low. For concentrate, dose bench samples and scale up."),
            ("Should I use concentrate or whole fruit?",
             "Whole frozen fruit suits sours, saisons and fruited ales. Concentrate is easier to dose consistently and adds little volume, which suits stouts and high-gravity beers."),
            ("Does Black Currant change the color of beer?",
             "Yes. Its anthocyanins give a magenta to purple color that is most vivid in acidic beers."),
        ],
        "sources": [
            ("Homebrewers Association: How to add fruit to beer", "https://www.homebrewersassociation.org/how-to-brew/how-to-add-fruit-to-beer/"),
            ("Brew Your Own: Fruit brew, part 2, techniques", "https://byo.com/article/fruit-brew-part-2-techniques/"),
            ("Milk the Funk wiki: Soured fruit beer", "https://www.milkthefunk.com/wiki/Soured_Fruit_Beer"),
        ],
    },
    {
        "slug": "cassis-and-liqueurs",
        "name": "Cassis and liqueurs",
        "short": "Crème de cassis, fruit liqueurs, gins and brandies.",
        "title": "Making cassis and Black Currant liqueur: a distiller's guide",
        "description": "How distillers use Black Currants for crème de cassis, fruit liqueurs, flavored gin and RTD cocktails, and what the EU rules say about crème de cassis.",
        "lede": "Cassis is the Black Currant's most famous drink, and it needs real fruit. For an American distiller, a domestic source makes for a better story and a shorter supply chain.",
        "photo": "stills",
        "icon": "still",
        "ingredients": ["frozen-black-currants", "black-currant-concentrate", "dried-black-currants"],
        "body": """
<h2>Crème de cassis</h2>
<p>Crème de cassis is a sweet Black Currant liqueur most associated with Burgundy. Under EU spirit-drink rules, a product sold there as crème de cassis must contain at least 400 grams of sugar per liter and be at least 15% alcohol by volume. American producers aren't bound by those rules at home, but they describe the classic style: intensely fruity, dark and sweet.</p>
<p>The traditional method macerates the fruit in neutral spirit for weeks, then presses, filters and sweetens the infusion. Frozen berries work well for maceration because freezing has already broken their cells. Concentrate is useful for adjusting the fruit level batch to batch.</p>

<h2>Beyond cassis</h2>
<ul>
<li><b>Fruit liqueurs and cordials</b>, lighter in sugar than crème de cassis.</li>
<li><b>Flavored gin and vodka</b>, where Black Currant's resinous, piney aroma sits well with juniper.</li>
<li><b>Fruit brandy</b> from fermented Black Currant mash.</li>
<li><b>Ready-to-drink cocktails</b>, where concentrate gives consistent color and flavor across a run.</li>
</ul>

<h2>A story on the label</h2>
<p>Most American cassis makers import their fruit. Current Cassis makes its liqueur with Black Currants grown at Walnut Grove Farm, as press coverage of the liqueur has reported. A spirit made with New York-grown Black Currants comes with a history: the fruit was banned in the state for nearly a century.</p>
""",
        "faqs": [
            ("What is crème de cassis made from?",
             "Black Currants macerated in spirit and sweetened. EU rules require at least 400 g of sugar per liter and at least 15% alcohol for products sold there under that name."),
            ("Can I use frozen Black Currants for liqueur?",
             "Yes. Freezing breaks the fruit's cells, which helps the spirit extract color and flavor during maceration."),
        ],
        "sources": [
            ("EU Regulation 110/2008, Annex II, crème de cassis (as retained on legislation.gov.uk)", "https://www.legislation.gov.uk/eur/2008/110/annex/II/division/1/division/34?view=plain"),
            ("Regulation (EU) 2019/787 on spirit drinks", "https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng"),
        ],
    },
    {
        "slug": "cider-and-mead",
        "name": "Cider and mead",
        "short": "Fruited hard ciders and Black Currant melomels.",
        "title": "Black Currant cider and mead: how makers use the fruit",
        "description": "Using Black Currant concentrate and frozen berries in hard cider and mead (melomel): formats, timing, color and sulfite notes.",
        "lede": "Black Currant gives cider a jewel color and gives mead the acidity and tannin that honey lacks. A little goes a long way in both.",
        "photo": "wine_barrels",
        "icon": "cider",
        "ingredients": ["black-currant-concentrate", "frozen-black-currants"],
        "body": """
<h2>Cider</h2>
<p>Cider makers add Black Currant either during fermentation, where it ferments out and integrates, or after, as a blend or back-sweetening component for a fresher fruit note. Concentrate is the simpler option for consistency across batches. Black Currant's acidity can tip a sharp cider too far, so blend into a softer base or adjust sweetness to balance.</p>

<h2>Mead</h2>
<p>A fruit mead is called a melomel. Honey alone gives a soft, sometimes flabby must; Black Currant adds the acidity, tannin and color to give it structure. Mead makers commonly add whole frozen fruit in secondary, where it contributes more aroma, or in primary for a drier, more integrated fruit character.</p>

<h2>Keeping the color</h2>
<p>If you use sulfites, expect some loss of color: sulfur dioxide bleaches anthocyanins. Oxygen, warmth and time fade them too. The <a href="/science/anthocyanins-and-color/">color page</a> explains why.</p>
""",
        "faqs": [
            ("What is a Black Currant melomel?",
             "A mead made with Black Currants. The fruit adds acidity, tannin and color to the honey base."),
            ("Why did my Black Currant cider lose color?",
             "Sulfites, oxygen, warmth and time all fade anthocyanins. Adding fruit later and storing cold keeps more color."),
        ],
        "sources": [],
    },
    {
        "slug": "winemaking",
        "name": "Fruit wine",
        "short": "Fruit wines, cassis-style dessert wines and sangria.",
        "title": "Black Currant wine: fruit wines and dessert wines",
        "description": "How wineries use frozen Black Currants and concentrate for fruit wines, cassis-style dessert wines and wine cocktails.",
        "lede": "Black Currant makes a fruit wine with real backbone. New York winemakers have been doing it since soon after the state lifted its ban.",
        "photo": "wine_cellar",
        "icon": "wine",
        "ingredients": ["frozen-black-currants", "black-currant-concentrate"],
        "body": """
<h2>Fruit wine</h2>
<p>Black Currant juice is far more acidic and tannic than grape juice, so fruit winemakers balance the must, typically with water and sugar or honey, before fermenting. The result can carry the dark-fruit depth that wine drinkers know as "cassis" from Cabernet Sauvignon. Montezuma Winery in Seneca Falls, New York, makes a fruit wine with CurrantC™ Black Currants.</p>

<h2>Dessert and fortified styles</h2>
<p>Black Currant suits port-style and dessert wines, where sweetness and alcohol balance its acidity. A cassis-style dessert wine from New York-grown fruit carries the story of a berry banned in the state for nearly a century.</p>

<h2>Wine cocktails and sangria</h2>
<p>Concentrate is a fast way to build Black Currant sangria, spritzes and tasting-room cocktails, and it keeps the color consistent from batch to batch.</p>
""",
        "faqs": [
            ("Can you make wine from Black Currants?",
             "Yes. Black Currant fruit wine is made widely, usually by balancing the very acidic juice with water and sugar or honey before fermentation."),
            ("Does Cabernet Sauvignon contain Black Currant?",
             "No. 'Cassis' or 'blackcurrant' is a tasting term for an aroma in the wine, not an ingredient."),
        ],
        "sources": [
            ("Cornell Chronicle: Welcome back black currants (2006)", "https://news.cornell.edu/node/276700"),
            ("Decanter: Blackcurrant (tasting term)", "https://www.decanter.com/learn/blackcurrant-45176/"),
        ],
    },
    {
        "slug": "baking-and-pastry",
        "name": "Baking and pastry",
        "short": "Scones, muffins, tarts, clafoutis and fillings.",
        "title": "Baking with Black Currants: scones, muffins and tarts",
        "description": "How bakeries use frozen Black Currants, preserves and dried currants in scones, muffins, tarts and fillings, with tips on color bleed and sweetness.",
        "lede": "Frozen Black Currants bake much like blueberries, with a tarter, darker result. For a bakery, that makes a familiar product taste new.",
        "photo": "scones",
        "icon": "bake",
        "ingredients": ["frozen-black-currants", "black-currant-preserves", "dried-black-currants", "black-currant-concentrate"],
        "body": """
<h2>Formats for a pastry kitchen</h2>
<ul>
<li><b>Frozen whole berries</b> for scones, muffins, clafoutis, pies, crumbles and compotes.</li>
<li><b>No-sugar-added preserves</b> for thumbprints, tarts, Linzer cookies, cake fillings and laminated pastry. They are 100% fruit, so you control the sweetness.</li>
<li><b>Dried Black Currants</b> for scones, breads and granola, where you want chew and pockets of sharp fruit.</li>
<li><b>Concentrate</b> for glazes, icings and mousses, adding color and flavor without much liquid.</li>
</ul>

<h2>Working tips</h2>
<ul>
<li><b>Fold in frozen.</b> Adding the berries straight from the freezer limits color bleeding into the batter.</li>
<li><b>Sweeten to taste.</b> Black Currants are much tarter than blueberries. Recipes built for blueberries may need a little more sugar, or a sweet partner such as white chocolate, vanilla or almond.</li>
<li><b>Lean on the pectin.</b> Black Currants are rich in pectin, so jams and fillings set readily.</li>
<li><b>Watch the color.</b> In batters with baking soda, the higher pH can push Black Currant toward blue-gray. A little acid, such as buttermilk or lemon, keeps it purple-red.</li>
</ul>

<h2>Menu ideas</h2>
<p>Black Currant scones with lemon glaze; Black Currant and almond tart; dark chocolate and Black Currant brownies; a seasonal Black Currant croissant. McCormick's Flavor of the Year announcement makes a seasonal special an easy introduction for customers.</p>
""",
        "faqs": [
            ("Can I substitute Black Currants for blueberries in muffins?",
             "Yes. Expect a tarter, deeper flavor and stronger color. Fold the berries in frozen and consider a little more sugar."),
            ("Why did my Black Currant muffins turn blue-green?",
             "Anthocyanins shift toward blue and gray at higher pH, and baking soda raises it. Adding some acid, such as buttermilk or lemon juice, keeps the color red-purple."),
        ],
        "sources": [],
    },
    {
        "slug": "cafes-and-juice-bars",
        "name": "Cafés and juice bars",
        "short": "Syrups, lemonades, sodas, smoothies and tea drinks.",
        "title": "Black Currant syrup, lemonade and smoothies for cafés",
        "description": "How cafés and juice bars use Black Currant concentrate and nectar for house syrups, lemonades, sodas, smoothies and iced tea.",
        "lede": "A 5:1 concentrate is the most flexible Black Currant format for a café counter: syrup, lemonade, soda and smoothie base from one jug, with the sweetness up to you.",
        "photo": "lemonade",
        "icon": "cup",
        "ingredients": ["black-currant-concentrate", "black-currant-nectar", "frozen-black-currants", "black-currant-preserves"],
        "body": """
<h2>One concentrate, several drinks</h2>
<ul>
<li><b>House syrup.</b> Warm the concentrate with sugar to taste for a syrup that flavors lattes, iced teas, lemonades and sodas. Because the concentrate has no added sugar, you decide how sweet it is.</li>
<li><b>Lemonade and soda.</b> Black Currant's acidity and color make a striking magenta lemonade or soda with little else added.</li>
<li><b>Smoothies.</b> A small amount of concentrate, or a handful of frozen berries, adds tart depth and color to a fruit or yogurt base.</li>
<li><b>Tea drinks.</b> Black Currant and black tea is a classic pairing, hot or iced.</li>
</ul>

<h2>Ready to pour</h2>
<p>For a grab-and-go fridge, Black Currant nectar comes in 16 oz bottles, made with concentrate and lightly sweetened. It also works as a ready-made base for spritzers and zero-proof drinks.</p>

<h2>Start small</h2>
<p>Concentrate is intense. Build a recipe by adding it in small measured steps and tasting, then write down the ratio so every batch matches.</p>
""",
        "faqs": [
            ("How do I make Black Currant syrup from concentrate?",
             "Warm the concentrate with sugar to taste until it dissolves, then cool and refrigerate. The concentrate has no added sugar, so you set the sweetness."),
            ("Is Black Currant nectar the same as juice?",
             "No. Nectar is made with concentrate and lightly sweetened, ready to drink. Concentrate is pure juice with the water removed."),
        ],
        "sources": [],
    },
    {
        "slug": "ice-cream-and-sorbet",
        "name": "Ice cream and sorbet",
        "short": "Sorbets, gelato, swirls and frozen desserts.",
        "title": "Black Currant sorbet and ice cream: color and flavor tips",
        "description": "How gelato and ice cream makers use Black Currant concentrate, frozen berries and preserves, and why the color turns violet in dairy.",
        "lede": "Black Currant makes one of the most vivid sorbets there is, and a ripple that cuts through rich ice cream. Its chemistry explains how the color will look.",
        "photo": "sorbet",
        "icon": "icecream",
        "ingredients": ["frozen-black-currants", "black-currant-concentrate", "black-currant-preserves"],
        "body": """
<h2>Sorbet</h2>
<p>Black Currant's acidity and natural pectin help sorbet hold a smooth texture and a deep magenta color. Purée frozen berries and strain out the seeds, or use concentrate for a seed-free base. Balance the tartness with sugar to your target sweetness and freezing point.</p>

<h2>Ice cream and gelato</h2>
<p>In a dairy base, Black Currant turns violet rather than red. Anthocyanins shift toward purple as the pH rises, and milk is far less acidic than fruit. A ripple of preserves or a reduced purée keeps a sharper fruit flavor and a darker streak than mixing fruit through the whole base.</p>

<h2>Pairings</h2>
<p>Vanilla, dark chocolate, licorice, mint and honey all work with Black Currant. A Black Currant sorbet beside a vanilla or cheesecake ice cream is a classic contrast.</p>
""",
        "faqs": [
            ("Why is my Black Currant ice cream purple instead of red?",
             "Black Currant's anthocyanins are red in acid and shift toward purple as the pH rises. Dairy is much less acidic than the fruit."),
        ],
        "sources": [],
    },
    {
        "slug": "cocktails-and-bars",
        "name": "Cocktails and bars",
        "short": "Kir, El Diablo, house cordials and zero-proof drinks.",
        "title": "Black Currant cocktails: kir, El Diablo and house cordials",
        "description": "Classic Black Currant cocktails like the kir, kir royale and El Diablo, plus how bars use concentrate and nectar for cordials and zero-proof drinks.",
        "lede": "Bartenders have used Black Currant for a century, mostly through crème de cassis. A concentrate lets a bar make its own version and set the sugar level.",
        "photo": "cocktail_coupe",
        "icon": "cocktail",
        "ingredients": ["black-currant-concentrate", "black-currant-nectar", "black-currant-preserves"],
        "body": """
<h2>The classics</h2>
<ul>
<li><b>Kir.</b> Crème de cassis topped with dry white wine, named after Félix Kir, a mayor of Dijon.</li>
<li><b>Kir royale.</b> The same, with sparkling wine.</li>
<li><b>El Diablo.</b> Tequila, crème de cassis, lime and ginger beer.</li>
</ul>

<h2>A house Black Currant cordial</h2>
<p>Sweeten concentrate to taste, add a little acid if needed, and you have a house cordial to use wherever a recipe calls for cassis, with the sugar under your control. It also adds color and depth to sours, spritzes and highballs, and pairs well with gin, aged rum and whiskey.</p>

<h2>Zero-proof</h2>
<p>Black Currant has enough acidity, tannin and aroma to give a non-alcoholic drink the structure that spirits usually supply. Nectar topped with soda water and citrus is a ready-made starting point.</p>
""",
        "faqs": [
            ("What is in a kir royale?",
             "Crème de cassis topped with sparkling wine. A kir uses dry white wine instead."),
            ("Can I use Black Currant concentrate instead of crème de cassis?",
             "Yes, for flavor and color, but concentrate has no alcohol or added sugar. Sweeten it to taste to make a cordial."),
        ],
        "sources": [],
    },
    {
        "slug": "savory-cooking",
        "name": "Savory cooking",
        "short": "Glazes, pan sauces, vinaigrettes and cheese boards.",
        "title": "Cooking with Black Currants: glazes, sauces and pairings",
        "description": "How chefs use Black Currant preserves and concentrate in glazes, pan sauces and vinaigrettes for duck, lamb, pork and game, and on cheese boards.",
        "lede": "Black Currant's sharp acidity and depth make it a natural partner for rich meats and strong cheeses, which is how much of Europe cooks with it.",
        "photo": "plated",
        "icon": "pan",
        "ingredients": ["black-currant-preserves", "black-currant-concentrate", "dried-black-currants"],
        "body": """
<h2>Glazes and pan sauces</h2>
<p>Preserves or concentrate reduced with stock, wine or vinegar make a glossy sauce for duck, venison, lamb and pork. The fruit's acidity cuts through fat the way a red wine reduction does, with more fruit. McCormick's 2026 forecast pointed to Black Currant pork glazes and savory reductions among the ways chefs are using it.</p>

<h2>Dressings</h2>
<p>A spoon of concentrate in a vinaigrette gives a dark, tart dressing for bitter greens, roasted beets and grain bowls.</p>

<h2>Cheese boards</h2>
<p>No-sugar-added Black Currant preserves sit well beside aged cheddar, blue cheese and fresh goat cheese. Dried Black Currants add chew and sharpness to a board or a salad.</p>
""",
        "faqs": [
            ("What meat goes with Black Currant sauce?",
             "Duck, venison, lamb and pork are classic partners, because the fruit's acidity balances their richness."),
        ],
        "sources": [
            ("CTV News: McCormick names black currant 2026 Flavour of the Year", "https://www.ctvnews.ca/lifestyle/article/mccormick-predicts-this-flavour-will-dominate-menus-in-2026/"),
            ("McCormick: 2026 Flavor of the Year, Black Currant", "https://news.mccormick.com/2025-12-09-McCormick-R-Unveils-the-2026-Flavor-of-the-Year-Black-Currant"),
        ],
    },
]
