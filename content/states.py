"""State rules on currant plants, for the map on the home page and the restrictions article.

Only states with a cited source are listed. Everything else shows as "not listed here", which is
not a claim that planting is allowed. Rules change: re-check each source before republishing.
status: "prohibited" (Black Currant plants banned statewide or barred from entering the state),
        "conditions" (permits, approved varieties or movement rules).
"""

STATE_RULES = {
    "Maine": ("prohibited", "Planting or possessing European Black Currant, including jostaberries, is prohibited statewide. Other currants and gooseberries are banned in many towns.",
              "Maine Forest Service, 2024", "https://apps.web.maine.gov/dacf/mfs/forest_health/documents/wpbr_list.pdf"),
    "Massachusetts": ("prohibited", "All Black Currant cultivars are banned, with no permit available. Red and white currants and gooseberries need a permit and are prohibited in many towns.",
                      "UMass Extension", "https://www.umass.edu/agriculture-food-environment/landscape/fact-sheets/white-pine-blister-rust-ribes-species"),
    "North Carolina": ("prohibited", "Currant and gooseberry plants can't legally be brought into or grown in the state.",
                       "NC Department of Agriculture", "https://www.ncagr.gov/plant-industry-white-pine-blister-rust"),
    "Virginia": ("prohibited", "European Black Currant plants may not be moved to any destination in Virginia.",
                 "Virginia Administrative Code 2VAC5-450-40", "https://law.lis.virginia.gov/admincode/title2/agency5/chapter450/section40/"),
    "West Virginia": ("prohibited", "European Black Currant may not be moved to any destination in the state, and all currants and gooseberries are prohibited in a list of protected counties.",
                      "WV Department of Agriculture", "https://agriculture.wv.gov/wv_blister_rust_quarantine"),
    "Delaware": ("prohibited", "No one may possess or transport Black Currant or golden currant plants. Other currants and gooseberries need a permit.",
                 "Delaware Administrative Code, Title 3, 803", "https://archive.regulations.delaware.gov/AdminCode/title3/800/803.shtml"),
    "New Hampshire": ("conditions", "Listed currant and gooseberry varieties can be planted with a state permit. Cr-type Black Currants are no longer allowed after a new race of the rust was found there.",
                      "Society for the Protection of NH Forests", "https://www.forestsociety.org/news-article/usda-forest-service-study-confirms-mutated-white-pine-pathogen"),
    "New York": ("conditions", "Black Currants have been legal to grow again since 2003. State law still regulates which cultivars may be planted. Home of Walnut Grove Farm.",
                 "NY Environmental Conservation Law § 9-1301", "https://nysenate.gov/legislation/laws/ENV/9-1301"),
    "Michigan": ("conditions", "Regulates currant and gooseberry plants, with permits and restrictions in its white pine blister rust control area.",
                 "Michigan Department of Agriculture and Rural Development", "https://www.michigan.gov/pestquarantines"),
}

STATUS_LABEL = {"prohibited": "Black Currant plants prohibited", "conditions": "Allowed with permits or limits", "none": "Not listed here"}
