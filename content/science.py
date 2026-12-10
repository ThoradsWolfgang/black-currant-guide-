"""Science articles. Composition and chemistry only: no health, medical or "x times" claims.
Nutrient figures come from USDA FoodData Central (see content/nutrition.py)."""

ARTICLES = [
    {
        "slug": "black-currant-nutrition",
        "name": "Black Currant nutrition",
        "title": "Black Currant nutrition facts per 100 g (USDA data)",
        "description": "Vitamin C, potassium, iron and the rest of the Black Currant's USDA nutrient profile, compared with orange, blueberry, kiwi and Zante currants.",
        "lede": "A Black Currant is small, tart and unusually dense in vitamin C. Here is what 100 grams of the raw fruit contains, according to the USDA, and how it compares with fruit you know.",
        "photo": "berries_table",
        "icon": "leaf",
        "body": """
<p>The figures below are the USDA's FoodData Central record for raw European Black Currants (<i>Ribes nigrum</i>). Values for any fruit vary with variety, ripeness and growing season, so treat them as typical rather than exact.</p>

[[nutrient_chart]]

<h2>Per 100 grams, raw</h2>
[[nutrition_table]]

<h2>What stands out</h2>
<ul>
<li><b>Vitamin C.</b> 181 mg per 100 g, about twice the adult Daily Value of 90 mg. That is more than orange, kiwifruit or strawberry, per 100 g.</li>
<li><b>Minerals.</b> More potassium, iron and calcium than most fresh fruit, though a little less potassium than banana.</li>
<li><b>Color.</b> The near-black skin comes from anthocyanins, a family of pigments covered on the <a href="/science/anthocyanins-and-color/">anthocyanins page</a>.</li>
<li><b>Energy.</b> About 63 calories per 100 g, mostly from carbohydrate.</li>
</ul>

<h2>Processed forms</h2>
<p>Nutrient content changes with processing. Freezing keeps most of the fruit's makeup intact. Juicing removes skins and seeds; concentrating juice removes water, so a 5:1 concentrate carries the soluble parts of the juice in a fifth of the volume. Sweetened products such as nectar, syrup and sweetened dried fruit add sugar. For a specific product's values, check its own nutrition label.</p>

<h2>About health claims</h2>
<p>Researchers study Black Currant compounds, especially the anthocyanins, for a range of possible effects. This site describes what is in the fruit and how it is used. It does not make health claims, and nothing here is medical advice.</p>
""",
        "faqs": [
            ("How much vitamin C is in Black Currants?",
             "181 mg per 100 g of raw fruit, according to USDA FoodData Central. That is about twice the adult Daily Value of 90 mg."),
            ("Do Black Currants have more vitamin C than oranges?",
             "Per 100 g, yes. The USDA lists 181 mg for raw Black Currants and 53.2 mg for raw oranges."),
            ("Do Black Currants have more potassium than bananas?",
             "No. The USDA lists 322 mg of potassium per 100 g for raw Black Currants and 358 mg for raw bananas. Black Currants do have more than most other fresh fruit."),
            ("How many calories are in Black Currants?",
             "About 63 calories per 100 g of raw fruit."),
        ],
        "sources": [
            ("USDA FoodData Central: Currants, european black, raw (FDC 173963)", "https://fdc.nal.usda.gov/food-details/173963/nutrients"),
            ("FDA: Daily Value on the Nutrition Facts label", "https://www.fda.gov/food/nutrition-facts-label/daily-value-nutrition-and-supplement-facts-labels"),
            ("UCD Institute of Food and Health: Plant foods, blackcurrants and blackberries", "https://www.ucd.ie/foodandhealth/t4media/PlantFoods%20ISSUE%2018%20Blackcurrants%20%20blackberries.pdf"),
        ],
    },
    {
        "slug": "anthocyanins-and-color",
        "name": "Anthocyanins and color",
        "title": "Black Currant anthocyanins: the chemistry of the color",
        "description": "Which anthocyanins give Black Currants their color, how much the berries contain, and how pH, heat and sulfites change the color in drinks and food.",
        "lede": "Black Currant juice stains everything it touches. The pigments behind that color are anthocyanins, and four of them do almost all the work.",
        "photo": "berries_heap",
        "icon": "drop",
        "body": """
<h2>Four pigments</h2>
<p>Anthocyanins are water-soluble pigments found in many red, purple and blue plants. Black Currants contain more than a dozen, but four account for about 97–98% of the total: delphinidin-3-rutinoside, cyanidin-3-rutinoside, delphinidin-3-glucoside and cyanidin-3-glucoside. In a study of many cultivars over three years, delphinidin-3-rutinoside made up roughly 37–64% of the total and cyanidin-3-rutinoside roughly 26–41%.</p>
<p>The two rutinosides are characteristic of Black Currants. Blueberries, by contrast, carry a wider mix built mostly on other anthocyanidins, such as malvidin.</p>

<h2>How much</h2>
<p>Total anthocyanin content usually falls between about 80 and 470 mg per 100 g of fresh fruit, depending on cultivar, ripeness and season. Some cultivars average close to 300 mg per 100 g.</p>

<h2>How the color behaves</h2>
[[diagram:ph]]
<p>Anthocyanins change color with pH. In acidic conditions they are red; as the pH rises toward neutral they shift to purple and then blue-gray, and they become less stable. Black Currants are naturally tart, which keeps their juice a deep red-purple.</p>
<ul>
<li><b>Acidity holds the color.</b> In sour beers, ciders, sodas and lemonades, Black Currant reads as vivid magenta. In a low-acid dairy base, such as ice cream, it leans toward violet.</li>
<li><b>Heat and time fade it.</b> Anthocyanins break down with prolonged heating, light and oxygen, so cooked or long-stored products drift toward brick red and brown. Short cooking and cold storage help.</li>
<li><b>Sulfites bleach it.</b> Sulfur dioxide, used in wine and cider making, reversibly bleaches anthocyanins, which is one reason a sulfited fruit wine can look paler.</li>
<li><b>Metal can dull it.</b> Contact with some metals, such as iron and tin, can turn anthocyanin color blue or gray. Stainless steel and glass are safe choices.</li>
</ul>
""",
        "faqs": [
            ("What gives Black Currants their color?",
             "Anthocyanins. Four of them, the rutinosides and glucosides of delphinidin and cyanidin, make up about 97–98% of the total."),
            ("Why does Black Currant turn purple in milk or ice cream?",
             "Anthocyanins are red in acid and shift toward purple and blue as the pH rises. Dairy is far less acidic than fruit juice."),
            ("Does cooking destroy the color?",
             "Long heating, light and oxygen gradually break anthocyanins down, so color fades toward brick red or brown. Brief cooking and cold storage keep more of it."),
        ],
        "sources": [
            ("Foods (2021): Anthocyanin profiles in blackcurrant cultivars over three years (PMC8394496)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8394496/"),
            ("Journal of Agricultural and Food Chemistry (2002): Anthocyanins from black currants (PubMed 12009991)", "https://pubmed.ncbi.nlm.nih.gov/12009991/"),
        ],
    },
    {
        "slug": "flavor-and-aroma",
        "name": "Flavor and aroma",
        "title": "What do Black Currants taste like? Flavor chemistry",
        "description": "Why Black Currants taste tart, deep and musky, the sulfur compound behind the famous 'catty' note, and how freezing changes the aroma.",
        "lede": "Black Currants are tart, deep and a little wild, with a musky edge that people either love or need time to learn. Chemists have pinned down where much of that comes from.",
        "photo": "bush_ripening",
        "icon": "nose",
        "body": """
<h2>Tart and deep</h2>
<p>The fruit is high in acid and has a relatively modest amount of sugar for its intensity, so it reads as tart, with an astringent finish from its tannins and other polyphenols. That structure is why Black Currant holds its own in a stout, a dark chocolate dessert or a sauce for duck, where a milder berry would disappear.</p>

<h2>Green, fruity, resinous</h2>
<p>In studies of fresh berries, the main groups of aroma compounds were C6 compounds (the green, grassy notes also found in cut leaves), esters (fruity) and terpenes (resinous and piney). Red Currants, by comparison, were dominated by C6 compounds and acids.</p>

<h2>The catty note</h2>
<p>Black Currant's most distinctive aroma comes from a sulfur compound, 4-methoxy-2-methyl-2-butanethiol. It was first identified in Black Currant buds, which perfumers extract as "bourgeon de cassis" absolute for fragrances and fruit flavors. Its scent is often described as "catty"; related sulfur compounds give boxwood and some Sauvignon Blanc wines a similar note. In 2016 researchers at the Technical University of Munich confirmed it in the berries themselves, at tiny concentrations that are still high enough to contribute to the aroma.</p>

<h2>Fresh versus frozen</h2>
<p>The same research group found that frozen storage sharply lowers the C6 "green" compounds and shifts the aroma toward terpenes. Frozen Black Currants and the products made from them tend to smell rounder and less leafy than berries straight from the bush. Keep that in mind when you compare a fresh-fruit trial with a production batch made from frozen fruit or concentrate.</p>

<h2>Cassis in a wine glass</h2>
<p>"Cassis" and "blackcurrant" are classic tasting terms for Cabernet Sauvignon and its blends, describing a dark, slightly leafy fruit note. If you have tasted that note in a glass of Bordeaux, you already know part of the Black Currant's flavor.</p>

<h2>Pairings that work</h2>
<p>Cooks and drink makers lean on Black Currant's acidity and depth. Classic partners include dark chocolate, vanilla, licorice and anise, mint, dairy and fresh cheeses, game birds and lamb, and spirits with weight, such as gin, aged rum and whiskey.</p>
""",
        "faqs": [
            ("What do Black Currants taste like?",
             "Tart and deep, with a dark-fruit flavor, a musky or 'catty' edge and an astringent finish. They are much less sweet than blueberries."),
            ("Why do Black Currants smell like cat?",
             "A sulfur compound, 4-methoxy-2-methyl-2-butanethiol, gives the 'catty' note. It is strongest in the buds and present in tiny amounts in the berries."),
            ("Do frozen Black Currants taste different from fresh?",
             "Their aroma shifts. Freezing sharply reduces the green, leafy C6 compounds, so frozen berries smell rounder and more resinous."),
        ],
        "sources": [
            ("Jung, Fastowski and Engel (2016): 4-methoxy-2-methyl-2-butanethiol in blackcurrant berries, Flavour and Fragrance Journal 31(6)", "https://agris.fao.org/search/en/records/65df763e0f3e94b9e5d89cb8"),
            ("Technical University of Munich: Volatile constituents of fresh blackcurrant and redcurrant fruits", "https://mediatum.ub.tum.de/?id=1427712"),
            ("Jung et al.: Analysis and sensory evaluation of volatile constituents of fresh blackcurrant, J. Agric. Food Chem.", "https://pherobase.com/literature/data/details/B/13818"),
            ("Decanter: Blackcurrant (tasting term)", "https://www.decanter.com/learn/blackcurrant-45176/"),
        ],
    },
    {
        "slug": "black-currant-seed-oil",
        "name": "Black Currant seed oil",
        "title": "Black Currant seed oil: GLA, ALA and stearidonic acid",
        "description": "The fatty acid profile of Black Currant seed oil: gamma-linolenic acid, alpha-linolenic acid and stearidonic acid, with typical ranges.",
        "lede": "Every Black Currant holds dozens of tiny seeds, and those seeds are rich in an unusual oil. It is one of the few common plant sources of gamma-linolenic acid.",
        "photo": "berries_bowl",
        "icon": "seed",
        "body": """
<h2>Oil content</h2>
<p>Black Currant seeds contain roughly 27–33% oil by weight, depending on cultivar, according to analyses of Canadian-grown seed. Among the <i>Ribes</i> fruits studied, Black Currant seeds carried the most oil and the most gamma-linolenic acid.</p>

<h2>Fatty acids</h2>
<div class="table-scroll"><table class="spec">
<thead><tr><th>Fatty acid</th><th>Type</th><th>Typical share of the oil</th></tr></thead>
<tbody>
<tr><td>Linoleic acid (LA)</td><td>omega-6</td><td>The largest single fatty acid</td></tr>
<tr><td>Gamma-linolenic acid (GLA)</td><td>omega-6</td><td>About 15–19%; 11–24% across 36 genotypes tested</td></tr>
<tr><td>Alpha-linolenic acid (ALA)</td><td>omega-3</td><td>About 13%; 10–19% across genotypes</td></tr>
<tr><td>Stearidonic acid (SDA)</td><td>omega-3</td><td>About 2–4%</td></tr>
</tbody></table></div>
<p>The combination is unusual. Evening primrose and borage oils are better-known GLA sources, but they contain little or no ALA or SDA. Black Currant seed oil carries all four.</p>

<h2>Where it comes from</h2>
<p>The seeds are a by-product of juice pressing, so seed oil production follows the juice industry. The oil is sold as a dietary supplement ingredient and used in skin care. This page describes its composition only.</p>
""",
        "faqs": [
            ("How much GLA is in Black Currant seed oil?",
             "Typically about 15–19% of the oil, with a range of roughly 11–24% across the 36 genotypes tested at Scotland's James Hutton Institute."),
            ("Is Black Currant seed oil omega-3 or omega-6?",
             "Both. It is mostly omega-6 (linoleic acid and GLA) but also contains omega-3 alpha-linolenic acid and stearidonic acid."),
        ],
        "sources": [
            ("Ruiz del Castillo et al.: GLA content of seeds of blackcurrant genotypes (James Hutton Institute)", "https://fruitgateway.hutton.ac.uk/pubs/file.asp?ID=342"),
            ("Ruiz del Castillo et al.: Fatty acid composition in seeds of blackcurrant genotypes (ISHS Acta Horticulturae 585)", "https://ishs.org/ishs-article/585_86/"),
            ("Bakowska-Barczak et al. (2009): Characterization of Canadian black currant seed oils and residues", "https://agris.fao.org/search/ru/records/65df3b080f3e94b9e5d647d3"),
            ("Piskernik et al. (2018): Fatty acid profiles of seeds from different Ribes species", "https://agris.fao.org/search/en/records/65de60e14c5aef494fdbb7d0"),
        ],
    },
    {
        "slug": "black-currant-vs-blueberry",
        "name": "Black Currant vs. blueberry",
        "title": "Black Currant vs. blueberry: taste, nutrition and uses",
        "description": "How Black Currants and blueberries differ in flavor, vitamin C, minerals and anthocyanins, and when to use each in baking and drinks.",
        "lede": "They look alike in a bowl and both stain your fingers, but Black Currants and blueberries are different plants that behave very differently in a recipe.",
        "photo": "blueberries",
        "icon": "compare",
        "body": """
<h2>Two different plants</h2>
<p>Black Currants (<i>Ribes nigrum</i>) grow on woody shrubs in hanging strings, called strigs, and are related to gooseberries. Blueberries (<i>Vaccinium</i> species) are in the heath family, alongside cranberries. A Black Currant has a glossy, tough skin; a blueberry wears a pale, dusty bloom.</p>

<h2>Taste</h2>
<p>Blueberries are mild and sweet, pleasant by the handful. Black Currants are sharply tart, deep and musky, and most people prefer them cooked, sweetened or blended. In a recipe, Black Currant flavor carries much further: a smaller amount colors and flavors a dish that would need far more blueberries.</p>

<h2>Nutrition per 100 g</h2>
<div class="table-scroll"><table class="spec compare">
<thead><tr><th>Raw, per 100 g</th><th>Black Currant</th><th>Blueberry</th></tr></thead>
<tbody>
<tr><td>Vitamin C</td><td>181 mg</td><td>9.7 mg</td></tr>
<tr><td>Potassium</td><td>322 mg</td><td>77 mg</td></tr>
<tr><td>Iron</td><td>1.54 mg</td><td>0.28 mg</td></tr>
<tr><td>Calcium</td><td>55 mg</td><td>6 mg</td></tr>
<tr><td>Calories</td><td>63</td><td>57</td></tr>
</tbody></table></div>
<p class="table-note">Source: USDA FoodData Central, SR Legacy records for raw fruit.</p>
<p>Both fruits are known for anthocyanins. Black Currants' are dominated by two pigments, delphinidin- and cyanidin-3-rutinoside, while blueberries carry a broader mix. See <a href="/science/anthocyanins-and-color/">anthocyanins and color</a>.</p>

<h2>In the kitchen and the brewhouse</h2>
<ul>
<li><b>Baking.</b> Frozen Black Currants bake much like blueberries in muffins, scones and pies, with a tarter, darker result. Their high pectin also makes jam set readily.</li>
<li><b>Drinks.</b> Black Currant's acidity and color suit sours, ciders, sodas and cocktails. Blueberry gives a softer, sweeter fruit note.</li>
<li><b>Swapping.</b> If you replace blueberries with Black Currants, expect more color and tartness, and consider extra sweetness or a blend of the two.</li>
</ul>
""",
        "faqs": [
            ("Are Black Currants the same as blueberries?",
             "No. Black Currants are Ribes, related to gooseberries; blueberries are Vaccinium, related to cranberries. They differ in taste, texture and nutrients."),
            ("Can I use Black Currants instead of blueberries in baking?",
             "Yes. Frozen Black Currants bake much like blueberries. Expect a tarter, deeper flavor and more color, and adjust sweetness to taste."),
            ("Which has more vitamin C, Black Currants or blueberries?",
             "Black Currants: 181 mg per 100 g against 9.7 mg for blueberries, according to the USDA."),
        ],
        "sources": [
            ("USDA FoodData Central: Currants, european black, raw (FDC 173963)", "https://fdc.nal.usda.gov/food-details/173963/nutrients"),
            ("USDA FoodData Central: Blueberries, raw", "https://fdc.nal.usda.gov/"),
            ("Foods (2021): Anthocyanin profiles in blackcurrant cultivars (PMC8394496)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8394496/"),
        ],
    },
    {
        "slug": "black-currants-vs-zante-currants",
        "name": "Black Currants vs. Zante currants",
        "title": "Black Currants vs. Zante currants: not the same fruit",
        "description": "Why the 'currants' in the baking aisle are dried grapes, how Zante currants got their name, and how they differ from true Black Currants.",
        "lede": "The little box of \"currants\" in an American baking aisle almost never holds Black Currants. Those are dried grapes, and they borrowed the name centuries ago.",
        "photo": "grapes_harvest",
        "icon": "grape",
        "body": """
<h2>Zante currants are grapes</h2>
<p>Zante currants are small dried grapes, made from a seedless variety called Black Corinth (<i>Vitis vinifera</i>). The English word "currant" itself comes from Corinth, the Greek port that shipped these raisins to medieval Europe as "raisins of Corinth." Zante is the Greek island also called Zakynthos, another center of the trade.</p>
<p>When English speakers met the shrub fruit we now call the currant, its berries looked enough like those little dried grapes to share the name. So two unrelated fruits ended up as "currants."</p>

<h2>How to tell them apart</h2>
<div class="table-scroll"><table class="spec compare">
<thead><tr><th></th><th>Black Currant</th><th>Zante currant</th></tr></thead>
<tbody>
<tr><td>Plant</td><td>Shrub, <i>Ribes nigrum</i></td><td>Grapevine, <i>Vitis vinifera</i> 'Black Corinth'</td></tr>
<tr><td>Usually sold</td><td>Frozen, as juice or concentrate, in preserves, sometimes dried</td><td>Dried, in the baking aisle</td></tr>
<tr><td>Taste</td><td>Tart, deep, musky</td><td>Sweet, raisin-like</td></tr>
<tr><td>Vitamin C, per 100 g</td><td>181 mg (raw)</td><td>4.7 mg (dried)</td></tr>
<tr><td>Calories, per 100 g</td><td>63 (raw)</td><td>283 (dried)</td></tr>
</tbody></table></div>
<p class="table-note">Source: USDA FoodData Central, SR Legacy records. Dried fruit is more concentrated, so it is higher in calories per 100 g.</p>

<h2>Reading the label</h2>
<p>"Currants" or "Zante currants" on a package almost always means dried grapes. Look for "Black Currants" or <i>Ribes nigrum</i> if you want the real thing. Dried Black Currants exist too, but they are tart enough that producers usually sweeten them; CurrantC™'s, for example, are sweetened with grape juice. Red and white currants are true currants as well. See <a href="/science/red-white-and-black-currants/">the currant family</a>.</p>
""",
        "faqs": [
            ("Are currants the same as raisins?",
             "The 'currants' sold dried in most American stores are Zante currants, a kind of small raisin made from Black Corinth grapes. True currants, like Black Currants, are a different fruit that grows on shrubs."),
            ("Can I use dried Black Currants instead of Zante currants?",
             "You can, but expect a much tarter, deeper flavor. Dried Black Currants are usually sweetened, so check the label."),
            ("Why are they both called currants?",
             "'Currant' comes from Corinth, the port that exported the dried grapes. The shrub berries were later named for their resemblance."),
        ],
        "sources": [
            ("USDA FoodData Central: Currants, zante, dried (SR 09085)", "https://fdc.nal.usda.gov/"),
            ("USDA FoodData Central: Currants, european black, raw (FDC 173963)", "https://fdc.nal.usda.gov/food-details/173963/nutrients"),
            ("Merriam-Webster: currant (etymology)", "https://www.merriam-webster.com/dictionary/currant"),
        ],
    },
    {
        "slug": "red-white-and-black-currants",
        "name": "Red, white and Black Currants",
        "title": "Red, white and Black Currants: the Ribes family",
        "description": "How black, red, white and pink currants, gooseberries and jostaberries are related, and how they differ in flavor, vitamin C and use.",
        "lede": "Currants and gooseberries all belong to one genus, <i>Ribes</i>. The family resemblance is real, but the fruits taste and behave quite differently.",
        "photo": "red_currants",
        "icon": "family",
        "body": """
<h2>The family</h2>
<ul>
<li><b>Black Currant</b> (<i>Ribes nigrum</i>): dark, aromatic, tart and musky. The most intensely flavored of the group, and the richest in vitamin C.</li>
<li><b>Red Currant</b> (<i>Ribes rubrum</i>): translucent scarlet berries, bright and sharp. A favorite for jellies, sauces and garnishes.</li>
<li><b>White and pink currants</b>: color forms of the Red Currant, generally milder and sweeter.</li>
<li><b>Gooseberry</b> (<i>Ribes uva-crispa</i>): larger, often striped berries, from sharply sour to sweet depending on variety and ripeness.</li>
<li><b>Jostaberry</b>: a hybrid of Black Currant and gooseberry, with dark fruit and a flavor between its parents.</li>
</ul>

<h2>Red versus Black</h2>
<div class="table-scroll"><table class="spec compare">
<thead><tr><th>Raw, per 100 g</th><th>Black Currant</th><th>Red Currant</th></tr></thead>
<tbody>
<tr><td>Vitamin C</td><td>181 mg</td><td>41 mg</td></tr>
<tr><td>Potassium</td><td>322 mg</td><td>275 mg</td></tr>
<tr><td>Iron</td><td>1.54 mg</td><td>1.0 mg</td></tr>
<tr><td>Calories</td><td>63</td><td>56</td></tr>
</tbody></table></div>
<p class="table-note">Source: USDA FoodData Central; the USDA reports red and white currants together.</p>
<p>In aroma studies, Black Currants were dominated by green C6 compounds, fruity esters and resinous terpenes, while Red Currants were dominated by C6 compounds and acids. In practice, Red Currant gives a clean, bright tartness and a pink to red color; Black Currant gives depth, musk and a dark magenta color.</p>

<h2>Using them</h2>
<p>Brewers use Red Currants for lighter sours, rosé-style ales and lambic-style beers, where color and brightness matter more than depth. Pastry chefs use them whole as garnish. Black Currants suit darker and more structured drinks and desserts. Note that the rust rules some states apply to <i>Ribes</i> plants can differ between Black Currants and the others; see <a href="/history/where-black-currants-are-restricted/">where Black Currants are restricted</a>.</p>
""",
        "faqs": [
            ("What is the difference between red and Black Currants?",
             "They are related species. Red Currants are translucent, bright and sharp; Black Currants are darker, more aromatic and musky, with more vitamin C (181 mg per 100 g against 41 mg)."),
            ("Are white currants a different fruit?",
             "No. White currants are a color form of the Red Currant, usually a little sweeter and milder."),
            ("Are gooseberries related to currants?",
             "Yes. Currants and gooseberries are both in the genus Ribes, and the jostaberry is a hybrid of Black Currant and gooseberry."),
        ],
        "sources": [
            ("USDA FoodData Central: Currants, red and white, raw (FDC 173964)", "https://fdc.nal.usda.gov/"),
            ("USDA FoodData Central: Currants, european black, raw (FDC 173963)", "https://fdc.nal.usda.gov/food-details/173963/nutrients"),
            ("Technical University of Munich: Volatile constituents of fresh blackcurrant and redcurrant fruits", "https://mediatum.ub.tum.de/?id=1427712"),
            ("UMass Extension: Currants and gooseberries in Massachusetts", "https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/currants-gooseberries-in-massachusetts"),
        ],
    },
]
