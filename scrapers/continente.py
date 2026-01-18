import requests
from bs4 import BeautifulSoup
from .base_scraper import BaseScraper, Product
import re
from fake_useragent import UserAgent

class ContinenteScraper(BaseScraper):
    def __init__(self):
        super().__init__("Continente")
        self.base_url = "https://www.continente.pt/pesquisa/?q="
        self.ua = UserAgent()

    def search(self, query: str) -> list[Product]:
        url = f"{self.base_url}{query}"
        headers = {'User-Agent': self.ua.random}
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'lxml')
            
            products = []
            tiles = soup.select('.product-tile')
            
            for tile in tiles:
                try:
                    name_elem = tile.select_one('.pwc-tile--description')
                    if not name_elem:
                        continue
                    name = name_elem.get_text(strip=True)
                    
                    price_elem = tile.select_one('.price')
                    if not price_elem:
                        continue
                        
                    price_text = price_elem.get_text(strip=True)
                    # Extract prices (find all currency looking patterns)
                    prices = re.findall(r'(\d+,\d{2})€?', price_text)
                    if not prices:
                        continue
                    
                    # Usually the last one is the current price, first might be original
                    # But text might be "PVPR 6,99€ 1,99€"
                    # We'll assume the lowest is the price, or last is current.
                    # Let's parse all commas to dots
                    float_prices = [float(p.replace(',', '.')) for p in prices]
                    current_price = min(float_prices)
                    original_price = max(float_prices) if len(float_prices) > 1 else None
                    
                    if original_price == current_price:
                        original_price = None

                    link_elem = name_elem.find_parent('a')
                    link = link_elem['href'] if link_elem else url
                    
                    # Image
                    img_elem = tile.select_one('img.ct-tile-image')
                    image_url = img_elem.get('data-src') or img_elem.get('src') if img_elem else None

                    # Debug
                    # print(f"Parsed {name}: prices={float_prices}, cur={current_price}, orig={original_price}")

                    products.append(Product(
                        name=name,
                        price=current_price,
                        original_price=original_price,
                        store=self.store_name,
                        url=link,
                        image_url=image_url
                    ))
                except Exception as e:
                    # print(f"Error parsing tile: {e}")
                    continue
                    
            return products
            
        except Exception as e:
            print(f"Error scraping Continente: {e}")
            return []
