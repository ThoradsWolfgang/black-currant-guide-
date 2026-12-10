"""History articles. Every claim traces to a source listed on the article.

House rules (from the CurrantC fact sheet): "the federal government" banned currants, not
"Congress"; New York's first commercial currant farm, never America's first; Greg Quinn led
the New York repeal, with Senator William J. Larkin Jr. and Cornell; never say currants are
legal everywhere now.
"""

TIMELINE = [
    ("1860s", "Currant jelly is an everyday product in the northern United States, sold in newspaper ads and on printed labels."),
    ("1900s", "White pine blister rust reaches North America on pine seedlings imported from Europe."),
    ("1911", "The federal government begins restricting currants and gooseberries. This is the date most accounts give for the ban."),
    ("1912", "The Plant Quarantine Act gives the USDA power to stop plant pests from spreading."),
    ("1917", "A federal blister rust control program starts uprooting and spraying wild and cultivated currants. It runs for five decades."),
    ("1966", "The federal ban is lifted as rust-resistant varieties arrive. The decision passes to the states, and many keep their bans."),
    ("2003", "New York's legislature votes unanimously to let Black Currants be grown again, after a campaign led by Greg Quinn."),
    ("2004", "Greg Quinn founds CurrantC™ at Walnut Grove Farm in Staatsburg, New York."),
    ("2025", "McCormick names Black Currant its 2026 Flavor of the Year."),
]

ARTICLES = [
    {
        "slug": "the-black-currant-ban",
        "name": "The Black Currant ban",
        "title": "Why were Black Currants banned in the US?",
        "description": "How the federal government banned Black Currants to protect white pine timber, why the ban lasted nearly a century, and how New York lifted it in 2003.",
        "lede": "For most of the twentieth century, growing Black Currants in much of the United States was against the law. The reason was a fungus, a timber industry and a berry caught in between.",
        "photo": "ledger",
        "icon": "ledger",
        "body": """
<p>Before the ban, currants were ordinary American fruit. Newspaper ads from the 1860s sold currant jelly, and New York was a leading grower of Red Currants. Then a disease of pine trees changed the fruit's fortunes for a hundred years.</p>

<h2>A fungus with two hosts</h2>
<p>White pine blister rust is caused by the fungus <i>Cronartium ribicola</i>. It reached North America in the early 1900s on infected pine seedlings imported from Europe. The fungus cannot spread directly from one pine to the next. To finish its life cycle it has to spend part of the year on a second host, a plant in the genus <i>Ribes</i>: currants and gooseberries. The <a href="/history/white-pine-blister-rust/">life cycle page</a> shows how it moves between the two.</p>
<p>Eastern white pine was one of the most valuable timber trees in the country. If the rust needed currants to spread, removing the currants looked like the cheapest way to protect the pines. A USDA yearbook from 1927 put it bluntly: the country could do without currants more easily than it could absorb the losses from blister rust.</p>

<h2>The federal ban</h2>
<p>Most accounts date the federal ban to 1911. The Library of Congress notes that the regulations from those years are hard to find, and that references to currants and blister rust become frequent in the 1920s and 1930s. The legal machinery came with the Plant Quarantine Act of 1912, which gave the USDA authority to stop plant pests from spreading between states. Currants fell under these domestic quarantines.</p>
<p>From 1917 a federal blister rust control program sent crews into the woods to pull up and spray currant and gooseberry bushes, wild and cultivated alike. The work went on for five decades. The European Black Currant, <i>Ribes nigrum</i>, was singled out: it is especially susceptible to the rust, and planted bushes could carry the disease into areas where wild <i>Ribes</i> were scarce.</p>

<h2>Why Europe kept its currants</h2>
<p>Europe had the same fungus but made a different choice. The five-needle pines the rust attacks were not native there and were planted more sparsely, so the trade-off favored the fruit. Black Currants stayed a staple of European kitchens, from French crème de cassis to Britain's Ribena, which first went on sale in 1938.</p>

<h2>1966: the decision passes to the states</h2>
<p>By the 1960s, breeders had produced currant varieties that resisted the rust, and the federal government lifted its ban in 1966. Control passed to the states. Many of them, especially in the Northeast where white pine matters most, kept their own rules in place. Some still do: see <a href="/history/where-black-currants-are-restricted/">where Black Currants are restricted</a>.</p>

<h2>2003: New York lifts its ban</h2>
<p>In 1999 Greg Quinn, who taught horticulture at the New York Botanical Garden for 20 years, bought Walnut Grove Farm in Staatsburg, in the Hudson Valley, with his wife, the photographer and film producer Carolyn Marks Blackwood. He had first come across Black Currants while cooking in a restaurant in Bavaria, and he wanted to grow them. New York's law said he couldn't.</p>
<p>Working with Cornell University Cooperative Extension on a feasibility study for a currant industry, Quinn drove to Albany week after week to make the case to legislators. State Senator William J. Larkin Jr. sponsored the bill they drafted together. In April 2003 the State Senate passed it unanimously, and the Assembly followed the next week, also unanimously. Governor George Pataki signed it later that year, as Chapter 290 of the Laws of 2003. The Wall Street Journal had already put the "currant guy" on its front page.</p>
<p>Quinn planted legally and founded CurrantC™ in 2004. Walnut Grove Farm became New York's first commercial currant farm, and it is home to America's only dedicated currant nursery. In 2006, Cornell reported that other New York growers were following, with the first Finger Lakes harvest going to Montezuma Winery for a fruit wine.</p>

<h2>A century later</h2>
<p>Most Americans have still never tasted a Black Currant, which is the long shadow of the ban. That is changing. McCormick named Black Currant its 2026 Flavor of the Year in December 2025, citing its versatility in food and drink, and brewers, distillers and pastry chefs are putting it on menus again.</p>
""",
        "faqs": [
            ("Are Black Currants illegal in the US?",
             "Not nationally. The federal ban was lifted in 1966 and the decision passed to the states. A few states still prohibit or restrict growing Black Currant plants to protect white pines, so rules depend on where you are."),
            ("Who banned Black Currants?",
             "The federal government, as part of its campaign against white pine blister rust in the early twentieth century. The ban is usually dated to 1911, and federal eradication work ran from 1917 into the 1960s. It was a set of USDA quarantine rules rather than a standalone act of Congress."),
            ("When did New York lift the ban?",
             "In 2003. The State Senate and Assembly both passed the repeal unanimously in April 2003, and Governor George Pataki signed it later that year."),
            ("Why did Europe not ban Black Currants?",
             "The pines the rust attacks were not native to Europe and were less central to its timber trade, so the fruit was judged worth keeping."),
        ],
        "sources": [
            ("Library of Congress, In Custodia Legis: America's Blackcurrant Ban (2022)", "https://blogs.loc.gov/law/2022/10/americas-blackcurrant-ban/"),
            ("Cornell Chronicle: Welcome back black currants (2006)", "https://news.cornell.edu/node/276700"),
            ("New York State Assembly, Agriculture Committee report, Chapter 290 of the Laws of 2003", "https://www.assembly.ny.gov/write/upload/comm/postings/2004/20040219_0009339"),
            ("USDA Forest Service: Impact of white pine blister rust on cultivated Ribes in New Hampshire", "https://research.fs.usda.gov/treesearch/56739"),
            ("UMass Extension: White pine blister rust and Ribes species", "https://www.umass.edu/agriculture-food-environment/landscape/fact-sheets/white-pine-blister-rust-ribes-species"),
            ("McCormick: 2026 Flavor of the Year, Black Currant (December 9, 2025)", "https://news.mccormick.com/2025-12-09-McCormick-R-Unveils-the-2026-Flavor-of-the-Year-Black-Currant"),
        ],
    },
    {
        "slug": "white-pine-blister-rust",
        "name": "White pine blister rust",
        "title": "White pine blister rust and currants, explained",
        "description": "How Cronartium ribicola moves between five-needle pines and currants, why Black Currants were targeted, and what rust-resistant varieties changed.",
        "lede": "The disease behind the ban needs two very different plants to survive: a five-needle pine and a currant or gooseberry. Take either away and the cycle breaks.",
        "photo": "white_pine",
        "icon": "pine",
        "body": """
<p><i>Cronartium ribicola</i> is a rust fungus. It attacks every North American five-needle pine, including eastern white pine, western white pine, sugar pine and whitebark pine. On pines it causes cankers that can girdle a branch or trunk and kill the tree. On currants and gooseberries it infects the leaves.</p>

<h2>How the cycle works</h2>
[[diagram:rust]]
<p>The fungus alternates between its hosts and cannot shortcut the loop. Spores from a pine cannot infect another pine. They have to land on a currant or gooseberry leaf, multiply there through the summer, and produce a different kind of spore that can only infect pine. That second kind of spore is fragile and travels only short distances, which is why the distance between currants and pines matters so much, and why eradication crews concentrated on bushes near pine stands.</p>

<h2>Why Black Currants were singled out</h2>
<p>All currants and gooseberries can host the rust, but the European Black Currant, <i>Ribes nigrum</i>, is especially susceptible. Planted bushes could also carry the disease into places where wild <i>Ribes</i> were rare. That is why several states still treat Black Currants more strictly than Red Currants or gooseberries.</p>

<h2>Resistant varieties</h2>
<p>Plant breeders went on to develop Black Currant cultivars that the rust could not infect. One source of that immunity was a gene called <i>Cr</i>, brought in from a related Asian species, <i>Ribes ussuriense</i>; 'Consort' and 'Crusader' are examples. 'Titania' was also bred for immunity, and other cultivars for partial resistance. These varieties helped persuade states to relax their rules.</p>
<p>The story did not end there. In 2008 researchers in Connecticut found rust on 'Titania', a cultivar bred for immunity. Later surveys led by the USDA Forest Service and New Hampshire's forest health service confirmed a new race of the fungus in New Hampshire that can infect <i>Cr</i> cultivars, and New Hampshire stopped allowing them to be planted. In that survey, partially resistant cultivars showed less severe infection on average than the <i>Cr</i> cultivars. Growers in the Northeast now pick varieties with these findings in mind, and follow their state's current rules.</p>

<h2>What it means if you're buying the fruit</h2>
<p>The rust lives on leaves and bark. The rules that grew out of it are about where plants can be grown, moved and sold: roots, cuttings and nursery stock. If you have a question about a specific product in your state, your state's department of agriculture is the authority.</p>
""",
        "faqs": [
            ("Do Black Currants kill pine trees?",
             "No. A fungus, Cronartium ribicola, damages the pines. Currants and gooseberries are its alternate host: the fungus needs them to complete its life cycle and spread from pine to pine."),
            ("Can white pine blister rust spread from pine to pine?",
             "No. Spores produced on pines can only infect currants or gooseberries, and only spores produced on those leaves can infect pines."),
            ("Are there rust-resistant Black Currants?",
             "Yes. Cultivars carrying the Cr gene were bred to be immune, and others are partially resistant. Since 2008 a new race of the fungus has been found that can infect some Cr cultivars in the Northeast, so state rules and variety choices have changed in places."),
        ],
        "sources": [
            ("Library of Congress, In Custodia Legis: America's Blackcurrant Ban (2022)", "https://blogs.loc.gov/law/2022/10/americas-blackcurrant-ban/"),
            ("UMass Extension: White pine blister rust and Ribes species", "https://www.umass.edu/agriculture-food-environment/landscape/fact-sheets/white-pine-blister-rust-ribes-species"),
            ("Maine Forest Service: White pine blister rust", "https://www.maine.gov/dacf/php/gotpests/diseases/white-pine-blister-rust.htm"),
            ("USDA Forest Service: Impact of white pine blister rust on resistant and previously immune Ribes in New Hampshire", "https://research.fs.usda.gov/treesearch/56739"),
            ("Plant Disease (PubMed): breakdown of the Cr resistance gene in cultivated Ribes", "https://www.pubmed.gov/30690984/"),
            ("Cornell Chronicle: Mutated white pine rust threatens Northeast trees (2013)", "https://news.cornell.edu/node/282538"),
        ],
    },
    {
        "slug": "where-black-currants-are-restricted",
        "name": "Where Black Currants are restricted",
        "title": "Where are Black Currants illegal? State rules in the US",
        "description": "Which US states still prohibit or restrict Black Currant plants to protect white pines, with links to each state's own rules.",
        "lede": "The federal ban ended in 1966, but the decision passed to the states. A handful still prohibit Black Currant plants, and others require permits or limit which varieties you can grow.",
        "photo": "pine_branch",
        "icon": "map",
        "body": """
<p>These rules are about plants: growing them, selling them and moving them across state lines. They exist to protect five-needle pines from <a href="/history/white-pine-blister-rust/">white pine blister rust</a>. Rules change, and some vary town by town or county by county, so treat this page as a starting point and confirm with your state's department of agriculture before you plant.</p>

<h2>States with the strictest rules on Black Currant plants</h2>
<div class="table-scroll"><table class="spec">
<thead><tr><th>State</th><th>What the state's own rules say</th></tr></thead>
<tbody>
<tr><td>Maine</td><td>Planting or possessing European Black Currant (<i>Ribes nigrum</i>), including jostaberries, is prohibited statewide. Other currants and gooseberries are banned in many towns. <a href="https://apps.web.maine.gov/dacf/mfs/forest_health/documents/wpbr_list.pdf">Maine Forest Service, 2024</a></td></tr>
<tr><td>Massachusetts</td><td>All Black Currant cultivars are banned, and no permit is available for them. Red and white currants and gooseberries need a permit and are prohibited in many towns. <a href="https://www.umass.edu/agriculture-food-environment/landscape/fact-sheets/white-pine-blister-rust-ribes-species">UMass Extension</a>, <a href="https://www.mass.gov/growing-red-currants-or-gooseberries-in-massachusetts">Mass.gov</a></td></tr>
<tr><td>North Carolina</td><td>Currant and gooseberry plants cannot legally be brought into or grown in the state. <a href="https://www.ncagr.gov/plant-industry-white-pine-blister-rust">NC Department of Agriculture</a></td></tr>
<tr><td>Virginia</td><td>European Black Currant plants may not be moved to any destination in Virginia. <a href="https://law.lis.virginia.gov/admincode/title2/agency5/chapter450/section40/">Virginia Administrative Code 2VAC5-450-40</a></td></tr>
<tr><td>West Virginia</td><td>European Black Currant may not be moved to any destination in the state, and all currants and gooseberries are prohibited in a list of protected counties. <a href="https://agriculture.wv.gov/wv_blister_rust_quarantine">WV Department of Agriculture</a></td></tr>
<tr><td>Delaware</td><td>No one may possess or transport Black Currant (or golden currant) plants. Other <i>Ribes</i> need a permit. <a href="https://archive.regulations.delaware.gov/AdminCode/title3/800/803.shtml">Delaware Administrative Code, Title 3, 803</a></td></tr>
</tbody></table></div>

<h2>States that allow currants with conditions</h2>
<ul>
<li><b>New Hampshire</b> lets listed currant and gooseberry varieties be planted with a permit from its Division of Forests and Lands, and no longer allows <i>Cr</i>-type Black Currants after a new race of the rust was found there.</li>
<li><b>Michigan</b> requires permits, and restricts Black Currant plants more tightly than other <i>Ribes</i>.</li>
<li><b>New York</b> allowed Black Currants again in 2003, and its Environmental Conservation Law still regulates which cultivars may be planted. <a href="https://nysenate.gov/legislation/laws/ENV/9-1301">NY ENV § 9-1301</a></li>
<li><b>New Jersey</b> and several other states regulate how <i>Ribes</i> plants are moved in.</li>
</ul>

<h2>Where Black Currants are grown commercially</h2>
<p>States where Black Currants are grown commercially include New York, Oregon, Vermont, Minnesota and Illinois. Walnut Grove Farm in Staatsburg, New York, has grown them since the state lifted its ban in 2003.</p>
""",
        "faqs": [
            ("In which states are Black Currants illegal?",
             "State rules change, but as of this page's last review Maine, Massachusetts, North Carolina, Virginia, West Virginia and Delaware prohibit Black Currant plants or their movement into the state. Others, such as New Hampshire and Michigan, require permits. Check with your state's department of agriculture."),
            ("Do these rules apply to Black Currant juice or jam?",
             "The rules are written about plants and propagating material, such as roots, cuttings and nursery stock, because the concern is the rust spreading to pines. If you're unsure about a particular product, ask your state's department of agriculture."),
            ("Can I grow Black Currants in New York?",
             "Yes. New York lifted its ban in 2003, and state law regulates which cultivars may be planted."),
        ],
        "sources": [
            ("Maine Forest Service: Areas regulated for currants, gooseberries and jostaberries (2024)", "https://apps.web.maine.gov/dacf/mfs/forest_health/documents/wpbr_list.pdf"),
            ("UMass Extension: White pine blister rust and Ribes species", "https://www.umass.edu/agriculture-food-environment/landscape/fact-sheets/white-pine-blister-rust-ribes-species"),
            ("NC Department of Agriculture: White pine blister rust", "https://www.ncagr.gov/plant-industry-white-pine-blister-rust"),
            ("Virginia Administrative Code 2VAC5-450-40", "https://law.lis.virginia.gov/admincode/title2/agency5/chapter450/section40/"),
            ("West Virginia white pine blister rust quarantine", "https://agriculture.wv.gov/wv_blister_rust_quarantine"),
            ("Delaware Administrative Code, Title 3, 803", "https://archive.regulations.delaware.gov/AdminCode/title3/800/803.shtml"),
            ("Society for the Protection of NH Forests: study confirms mutated white pine pathogen", "https://www.forestsociety.org/news-article/usda-forest-service-study-confirms-mutated-white-pine-pathogen"),
            ("New York Environmental Conservation Law § 9-1301", "https://nysenate.gov/legislation/laws/ENV/9-1301"),
        ],
    },
    {
        "slug": "black-currants-around-the-world",
        "name": "Black Currants around the world",
        "title": "Black Currants around the world: Ribena, cassis and more",
        "description": "Where Black Currants are grown and loved: Russia and Poland's harvests, Britain's Ribena, Burgundy's crème de cassis and the kir.",
        "lede": "Outside the United States, Black Currants never went away. They fill Britain's favorite cordial, Burgundy's most famous liqueur and a large share of Eastern Europe's fruit fields.",
        "photo": "bush_shade",
        "icon": "globe",
        "body": """
<h2>Who grows them</h2>
<p>Russia grows about two-thirds of the world's currants, according to FAO figures: around 510,000 tonnes in 2022 out of a world total near 765,000 tonnes. Poland is second and the European Union's largest producer, and Black Currants make up most of its harvest. Ukraine, Germany and the United Kingdom are also significant growers. These FAO totals include red and white currants as well as black.</p>

<h2>Britain and Ribena</h2>
<p>Ribena, a Black Currant cordial first sold in 1938, takes its name from <i>Ribes nigrum</i>. Today about 90% of Britain's Black Currant crop goes into it, grown by a few dozen farms under long-term contracts. Most of the varieties were bred at Scotland's James Hutton Institute.</p>

<h2>Burgundy and cassis</h2>
<p>In French, the Black Currant is <i>cassis</i>, and the word now names a whole category of drinks. Crème de cassis is a sweet Black Currant liqueur most closely tied to Burgundy and Dijon. Under EU rules it must contain at least 400 grams of sugar per liter and be at least 15% alcohol. Mixed with dry white wine it becomes a kir, named after Félix Kir, a postwar mayor of Dijon. With sparkling wine, it is a kir royale. See <a href="/uses/cassis-and-liqueurs/">cassis and liqueurs</a> for how makers use the fruit.</p>

<h2>A word for wine tasters</h2>
<p>Wine critics reach for "cassis" or "blackcurrant" to describe the dark-fruit aroma of Cabernet Sauvignon, so many Americans know the flavor's name before they have ever tasted the berry. The <a href="/science/flavor-and-aroma/">flavor page</a> explains what makes that aroma.</p>

<h2>Back in America</h2>
<p>American growers are rebuilding a crop that was cleared from much of the country for half a century. Walnut Grove Farm in New York's Hudson Valley grows Black Currants and propagates young plants at America's only dedicated currant nursery.</p>
""",
        "faqs": [
            ("Which country grows the most Black Currants?",
             "Russia, by a wide margin, followed by Poland. FAO figures combine all currant types, but Black Currants dominate in both countries."),
            ("What is cassis?",
             "Cassis is French for Black Currant. It also names crème de cassis, a sweet Black Currant liqueur associated with Burgundy."),
            ("What is in a kir?",
             "Crème de cassis topped with dry white wine. A kir royale uses sparkling wine instead."),
        ],
        "sources": [
            ("Helgi Library, from FAOSTAT: Currant production by country, 2022", "https://www.helgilibrary.com/charts/which-country-produces-the-most-currant"),
            ("FreshPlaza: Poland the largest producer of currants in the EU and second globally", "https://www.freshplaza.com/north-america/article/9138580/poland-the-largest-producer-of-currants-in-eu-and-second-globally/"),
            ("Suntory Beverage & Food GB&I: Ribena from bush to bottle", "https://suntorybeverageandfood-europe.com/en-GB/gbi/sustainability/planet/from-bush-to-bottle"),
            ("James Hutton Institute: Breeding resilient blackcurrants for Ribena", "https://www.hutton.ac.uk/case_study/breeding-resilient-sustainable-blackcurrants-ribena/"),
            ("EU Regulation 110/2008, Annex II, crème de cassis (as retained on legislation.gov.uk)", "https://www.legislation.gov.uk/eur/2008/110/annex/II/division/1/division/34?view=plain"),
            ("Decanter: Blackcurrant (tasting term)", "https://www.decanter.com/learn/blackcurrant-45176/"),
        ],
    },
]
