from scrapers.continente import ContinenteScraper
from scrapers.pingodoce import PingoDoceScraper
import argparse

def main():
    parser = argparse.ArgumentParser(description="Supermarket Promo Scraper")
    parser.add_argument("item", nargs="?", default="monster", help="Item to search for")
    args = parser.parse_args()
    
    query = args.item
    print(f"Searching for '{query}'...")

    scrapers = [
        ContinenteScraper(),
        PingoDoceScraper()
    ]

    all_products = []
    
    for scraper in scrapers:
        print(f"Checking {scraper.store_name}...")
        products = scraper.search(query)
        print(f"Found {len(products)} items in {scraper.store_name}")
        all_products.extend(products)

    # Filter for promotions if needed, or just print all
    print(f"\n--- Results for '{query}' ---")
    promos = [p for p in all_products if p.is_promo]
    
    if promos:
        print(f"Found {len(promos)} PROMOTIONS!")
        for p in promos:
            savings = p.original_price - p.price
            print(f"[{p.store}] {p.name} | {p.price}€ (Was {p.original_price}€) - Save {savings:.2f}€")
            print(f"Link: {p.url}\n")
    else:
        print("No promotions found.")
        
    print("\n--- All Finds ---")
    for p in all_products:
        print(f"[{p.store}] {p.name} | {p.price}€")

if __name__ == "__main__":
    main()
