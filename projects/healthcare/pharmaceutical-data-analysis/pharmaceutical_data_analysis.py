import requests
import pandas as pd
import matplotlib.pyplot as plt

# Retrieve a 100-record sample from the openFDA National Drug Code API.
URL = "https://api.fda.gov/drug/ndc.json?limit=100"
response = requests.get(URL, timeout=30)

if response.status_code != 200:
    print("API Error:", response.status_code)
    print(response.text)
    raise SystemExit("Unable to retrieve pharmaceutical data.")

data = response.json()
df = pd.DataFrame(data["results"])
print("API data retrieved successfully!")
print("Total records retrieved:", len(df))

print("\nFIRST FIVE RECORDS:")
print(df.head())
print("\nCOLUMN NAMES:")
print(df.columns.tolist())
print("\nDATASET INFORMATION:")
df.info()
print("\nMISSING VALUES:")
print(df.isnull().sum())

analysis_df = df[
    [
        "product_ndc",
        "generic_name",
        "brand_name",
        "labeler_name",
        "dosage_form",
        "route",
        "product_type",
        "marketing_category",
        "marketing_start_date",
        "marketing_end_date",
    ]
].copy()

for column in ["brand_name", "route", "marketing_end_date"]:
    analysis_df[column] = analysis_df[column].fillna("Not specified")

print("\nCLEANED DATASET:")
print(analysis_df.head())
print("\nMISSING VALUES AFTER CLEANING:")
print(analysis_df.isnull().sum())
print("\nCLEANED DATASET SHAPE:", analysis_df.shape)

analysis_df.to_csv("pharmaceutical_products_cleaned.csv", index=False)
analysis_df.to_excel("pharmaceutical_products_cleaned.xlsx", index=False)
print("\nCleaned datasets exported successfully!")

product_types = analysis_df["product_type"].value_counts()
print("\nPRODUCT TYPE DISTRIBUTION:")
print(product_types)
product_types.to_csv("product_type_distribution.csv")

dosage_forms = analysis_df["dosage_form"].value_counts()
print("\nDOSAGE FORM DISTRIBUTION:")
print(dosage_forms)
dosage_forms.to_csv("dosage_form_distribution.csv")

labelers = analysis_df["labeler_name"].value_counts().head(10)
print("\nTOP 10 LABELERS:")
print(labelers)
labelers.to_csv("top_10_labelers.csv")

routes = analysis_df["route"].value_counts()
print("\nROUTE OF ADMINISTRATION DISTRIBUTION:")
print(routes)
routes.to_csv("route_distribution.csv")

marketing_categories = analysis_df["marketing_category"].value_counts()
print("\nMARKETING CATEGORY ANALYSIS:")
print(marketing_categories)
marketing_categories.to_csv("marketing_category_distribution.csv")

plt.figure(figsize=(10, 6))
product_types.plot(kind="bar")
plt.title("Pharmaceutical Product Type Distribution")
plt.xlabel("Product Type")
plt.ylabel("Number of Products")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("product_type_distribution.png")
plt.close()

plt.figure(figsize=(10, 6))
dosage_forms.head(10).plot(kind="bar")
plt.title("Top 10 Pharmaceutical Dosage Forms")
plt.xlabel("Dosage Form")
plt.ylabel("Number of Products")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("dosage_form_distribution.png")
plt.close()

plt.figure(figsize=(10, 6))
labelers.plot(kind="bar")
plt.title("Top 10 Pharmaceutical Labelers")
plt.xlabel("Labeler")
plt.ylabel("Number of Products")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("top_10_labelers.png")
plt.close()

plt.figure(figsize=(10, 6))
routes.head(10).plot(kind="bar")
plt.title("Route of Administration Distribution")
plt.xlabel("Route")
plt.ylabel("Number of Products")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("route_distribution.png")
plt.close()

print("\n===================================")
print("PHARMACEUTICAL DATA ANALYSIS SUMMARY")
print("===================================")
print("Total products analyzed:", len(analysis_df))
print("Total columns analyzed:", len(analysis_df.columns))
print("\nMost common product type:")
print(product_types.index[0], "-", product_types.iloc[0])
print("\nMost common dosage form:")
print(dosage_forms.index[0], "-", dosage_forms.iloc[0])
print("\nMost frequently listed labeler:")
print(labelers.index[0], "-", labelers.iloc[0])
print("\nAll analyses and visualizations completed!")
