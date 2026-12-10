"""Nutrient data per 100 g, from USDA FoodData Central (SR Legacy records).

Black Currant: "Currants, european black, raw" (FDC 173963)
Red Currant: "Currants, red and white, raw" (FDC 173964)
Zante currants: "Currants, zante, dried" (SR 09085), dried grapes, shown for comparison
Orange: "Oranges, raw, all commercial varieties"; Blueberries, Strawberries, Kiwifruit (green)
and Banana: the matching "raw" SR Legacy records.

Daily Values are the FDA's adult DVs (21 CFR 101.9). Figures are shown as published by the
USDA, without rounding into multiples. Do not turn them into "x times" claims in copy.
"""

FDC_URL = "https://fdc.nal.usda.gov/food-details/173963/nutrients"

FOODS = [
    # key, label, kind, values per 100 g
    {"key": "black", "label": "Black Currant", "kind": "fresh", "hero": True,
     "v": {"vitc": 181, "k": 322, "fe": 1.54, "ca": 55, "mg": 24, "kcal": 63}},
    {"key": "red", "label": "Red Currant", "kind": "fresh",
     "v": {"vitc": 41, "k": 275, "fe": 1.0, "ca": 33, "mg": 13, "kcal": 56}},
    {"key": "kiwi", "label": "Kiwifruit", "kind": "fresh",
     "v": {"vitc": 92.7, "k": 312, "fe": 0.31, "ca": 34, "mg": 17, "kcal": 61}},
    {"key": "strawberry", "label": "Strawberry", "kind": "fresh",
     "v": {"vitc": 58.8, "k": 153, "fe": 0.41, "ca": 16, "mg": 13, "kcal": 32}},
    {"key": "orange", "label": "Orange", "kind": "fresh",
     "v": {"vitc": 53.2, "k": 181, "fe": 0.10, "ca": 40, "mg": 10, "kcal": 47}},
    {"key": "blueberry", "label": "Blueberry", "kind": "fresh",
     "v": {"vitc": 9.7, "k": 77, "fe": 0.28, "ca": 6, "mg": 6, "kcal": 57}},
    {"key": "banana", "label": "Banana", "kind": "fresh",
     "v": {"vitc": 8.7, "k": 358, "fe": 0.26, "ca": 5, "mg": 27, "kcal": 89}},
    {"key": "zante", "label": "Zante currants (dried grapes)", "kind": "dried",
     "v": {"vitc": 4.7, "k": 892, "fe": 3.26, "ca": 86, "mg": 41, "kcal": 283}},
]

NUTRIENTS = [
    {"key": "vitc", "lower": "vitamin C", "label": "Vitamin C", "unit": "mg", "dv": 90},
    {"key": "k", "lower": "potassium", "label": "Potassium", "unit": "mg", "dv": 4700},
    {"key": "fe", "lower": "iron", "label": "Iron", "unit": "mg", "dv": 18},
    {"key": "ca", "lower": "calcium", "label": "Calcium", "unit": "mg", "dv": 1300},
    {"key": "mg", "lower": "magnesium", "label": "Magnesium", "unit": "mg", "dv": 420},
    {"key": "kcal", "lower": "calories", "label": "Calories", "unit": "kcal", "dv": None},
]

NUTRIENT_NOTES = {
    "vitc": "Black Currants are one of the richest common fruits in vitamin C. Zante currants, which are dried grapes, have almost none.",
    "k": "Fresh Black Currants carry a little less potassium than banana. Dried fruit tops the list because drying removes the water and concentrates everything left.",
    "fe": "Black Currants have more iron than the other fresh fruits here. The dried grapes sold as Zante currants have more again, again because the water is gone.",
    "ca": "Black Currants have more calcium than most fresh fruit, though fruit is a small source of it overall.",
    "mg": "Magnesium in Black Currants sits close to banana's.",
    "kcal": "A tart berry with modest sugar: about 63 calories per 100 g. Dried fruit is several times higher because the water is gone.",
}

# Full Black Currant record for the nutrition table (per 100 g, raw). Same FDC record.
BLACK_CURRANT_TABLE = [
    ("Energy", "63 kcal"),
    ("Water", "81.96 g"),
    ("Protein", "1.40 g"),
    ("Fat", "0.41 g"),
    ("Carbohydrate", "15.38 g"),
    ("Vitamin C", "181 mg"),
    ("Potassium", "322 mg"),
    ("Phosphorus", "59 mg"),
    ("Calcium", "55 mg"),
    ("Magnesium", "24 mg"),
    ("Iron", "1.54 mg"),
    ("Manganese", "0.256 mg"),
    ("Copper", "0.086 mg"),
    ("Vitamin E", "1.00 mg"),
    ("Thiamin (B1)", "0.050 mg"),
    ("Riboflavin (B2)", "0.050 mg"),
    ("Vitamin B6", "0.066 mg"),
]


def chart_data():
    """JSON-ready rows for the nutrient comparison on the home and nutrition pages."""
    out = {"foods": [{"key": f["key"], "label": f["label"], "kind": f["kind"], "hero": f.get("hero", False), "v": f["v"]} for f in FOODS],
           "nutrients": NUTRIENTS, "notes": NUTRIENT_NOTES}
    return out
