import logging
import sqlite3
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://webscraper.io"
CATEGORIES = {
    "Laptops": "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops",
    "Tablets": "https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets",
    "Phones": "https://webscraper.io/test-sites/e-commerce/allinone/phones",
}

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
LOG_DIR = PROJECT_DIR / "logs"
DATA_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

RAW_FILE = DATA_DIR / "raw_products.csv"
CLEAN_CSV = DATA_DIR / "cleaned_products.csv"
CLEAN_EXCEL = DATA_DIR / "cleaned_products.xlsx"
DATABASE = DATA_DIR / "ecommerce_database.db"

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; LearningDataPipeline/1.0)"}


def extract_products():
    all_products = []
    session = requests.Session()
    session.headers.update(HEADERS)

    for category, start_url in CATEGORIES.items():
        current_url = start_url
        visited_pages = set()
        logging.info("Starting extraction: %s", category)

        while current_url and current_url not in visited_pages:
            visited_pages.add(current_url)
            try:
                response = session.get(current_url, timeout=30)
                response.raise_for_status()
                soup = BeautifulSoup(response.text, "html.parser")
                product_cards = soup.select("div.thumbnail")

                if not product_cards:
                    logging.warning("No products found on %s", current_url)

                for card in product_cards:
                    title_tag = card.select_one("a.title")
                    price_tag = card.select_one("h4.price")
                    description_tag = card.select_one("p.description")
                    rating_tag = card.select_one("div.ratings p[data-rating]")
                    review_tag = card.select_one("div.ratings p.pull-right")

                    product_url = None
                    if title_tag and title_tag.get("href"):
                        product_url = urljoin(BASE_URL, title_tag["href"])

                    all_products.append({
                        "product_name": (
                            title_tag.get("title") or title_tag.get_text(strip=True)
                            if title_tag else None
                        ),
                        "price": price_tag.get_text(strip=True) if price_tag else None,
                        "description": (
                            description_tag.get_text(" ", strip=True)
                            if description_tag else None
                        ),
                        "rating": rating_tag.get("data-rating") if rating_tag else None,
                        "reviews": review_tag.get_text(strip=True) if review_tag else None,
                        "category": category,
                        "product_url": product_url,
                        "scraped_at": datetime.now().isoformat(timespec="seconds"),
                    })

                next_link = (
                    soup.select_one("a[rel='next']")
                    or soup.select_one(".pagination li.next a")
                )
                current_url = (
                    urljoin(current_url, next_link["href"])
                    if next_link and next_link.get("href") else None
                )
                time.sleep(1)

            except requests.RequestException as error:
                logging.error("Extraction failed for %s: %s", current_url, error)
                break

        logging.info("Finished category: %s", category)

    raw_df = pd.DataFrame(all_products)
    raw_df.to_csv(RAW_FILE, index=False)
    logging.info("Raw extraction complete: %s records", len(raw_df))
    print(f"Raw records extracted: {len(raw_df)}")
    return raw_df


def clean_products(df):
    if df.empty:
        raise ValueError("No products were extracted.")

    df = df.copy()
    text_columns = ["product_name", "description", "category", "product_url"]
    for column in text_columns:
        df[column] = df[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    df["price"] = (
        df["price"].astype(str).str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df["reviews"] = pd.to_numeric(
        df["reviews"].astype(str).str.extract(r"(\d+)")[0],
        errors="coerce",
    )

    df = df.dropna(subset=["product_name", "price", "product_url"])
    df = df.drop_duplicates(subset=["product_url"])
    df["description"] = df["description"].fillna("Not specified")
    df["rating"] = df["rating"].fillna(0)
    df["reviews"] = df["reviews"].fillna(0).astype(int)
    df = df.reset_index(drop=True)

    logging.info("Cleaning complete: %s records", len(df))
    print(f"Clean records: {len(df)}")
    return df


def analyze_products(df):
    print("\nPRODUCT PIPELINE SUMMARY")
    print("-------------------------")
    print("Total products:", len(df))
    print("\nProducts by category:")
    print(df["category"].value_counts())
    print("\nAverage price by category:")
    print(df.groupby("category")["price"].mean().round(2))
    print("\nAverage product rating:")
    print(round(df["rating"].mean(), 2))
    logging.info("Product analysis completed.")


def store_products(df):
    df.to_csv(CLEAN_CSV, index=False)
    df.to_excel(CLEAN_EXCEL, index=False)
    with sqlite3.connect(DATABASE) as connection:
        df.to_sql("products", connection, if_exists="replace", index=False)
    logging.info("CSV, Excel and SQLite storage completed.")
    print("\nDATA STORAGE COMPLETED")
    print("CSV:", CLEAN_CSV)
    print("Excel:", CLEAN_EXCEL)
    print("Database:", DATABASE)


def run_pipeline():
    start_time = datetime.now()
    print("Starting E-Commerce Data Pipeline...")
    logging.info("Pipeline started.")
    try:
        raw_df = extract_products()
        clean_df = clean_products(raw_df)
        analyze_products(clean_df)
        store_products(clean_df)
        elapsed = datetime.now() - start_time
        print("\nPIPELINE SUCCESSFULLY COMPLETED")
        print("Execution time:", elapsed)
        logging.info("Pipeline completed successfully in %s", elapsed)
    except Exception as error:
        logging.exception("Pipeline failed: %s", error)
        print("\nPIPELINE FAILED:", error)


if __name__ == "__main__":
    run_pipeline()
