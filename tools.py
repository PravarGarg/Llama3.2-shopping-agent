import pandas as pd

products = pd.read_csv("products.csv")
reviews = pd.read_csv("reviews.csv")

ALIASES = {"phones": "phone", "smartphone": "phone", "smartphones": "phone",
           "smartwatches": "smartwatch", "earphone": "earphones",
           "earbuds": "earphones"}


def search_products(category: str, max_price: int) -> list:
    """Find the top rated products in a category within a budget.

    category: one of "phone", "smartwatch", "earphones"
    max_price: the highest price in rupees
    """
    category = category.lower().strip()
    category = ALIASES.get(category, category)
    if category not in {"phone", "smartwatch", "earphones"}:
        raise ValueError("category must be phone, smartwatch or earphones")

    if int(max_price) <= 0: 
        raise ValueError("The user has not given a budget. Ask them for a budget. Do not search yet")

    right_category = products["category"] == category
    in_budget = products["price"] <= int(max_price)

    matches = products[right_category & in_budget]
    matches = matches.sort_values("rating", ascending=False).head(5)
    return matches.to_dict("records")
#if __name__ == "__main__":
#   for p in search_products("earphones", 1000):
#   print(p["id"], p["price"], p["rating"], p["name"][:50])

def get_reviews(product_id: str) -> str:
    """Get the customer reviews for one product, using its id."""
    rows = reviews[reviews["product_id"] == product_id]
    if rows.empty:
        return "No reviews found"
    return str(rows["text"].iloc[0])

#first = search_products("earphones", 1000)[0]
#print(get_reviews(first["id"])[:300])