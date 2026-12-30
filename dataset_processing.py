import pandas as pd 

# loading the dataset as a dataframe
df = pd.read_csv("amazon.csv").drop_duplicates("product_id")

# process category types and delete irrelevant details 
df["leaf"] = df["category"].str.split("|").str[-1].str.lower()
keep = {"in-ear" : "earphones", "smartphones" : "phone", "smartwatches" : "smartwatch"}
df = df[df["leaf"].isin(keep)].copy()
df["category"] = df["leaf"].map(keep)

# convert each price and rating to a number .to_numeric... instead of a string 
df["price"] = pd.to_numeric(
    df["discounted_price"].str.replace(r"[₹,]", "", regex = True), errors = "coerce"
)
df["rating"] = pd.to_numeric(df["rating"], errors = "coerce")
df = df.dropna(subset = ["price", "rating"])

# shorten the content of the product name, product description and the review content - 
# to conserve the context window...
df["name"] = df["product_name"].str[:80]
df["specs"] = df["about_product"].str[:300]
df["text"] = df["review_content"].str[:1500]

# split into two files... products.csv and reviews.csv
df = df.rename(columns={"product_id": "id"})
df[["id", "name", "category", "price", "rating", "specs"]].to_csv(
    "products.csv", index=False)
df[["id", "text"]].rename(columns={"id": "product_id"}).to_csv(
    "reviews.csv", index=False)

# print(df["category"].value_counts())
# print(df[["name", "price", "rating"]].head())
