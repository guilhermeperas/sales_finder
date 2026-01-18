import requests
from bs4 import BeautifulSoup
from .base_scraper import BaseScraper, Product
import re
from fake_useragent import UserAgent

class PingoDoceScraper(BaseScraper):
    def __init__(self):
        super().__init__("Pingo Doce")
        self.base_url = "https://www.pingodoce.pt/pesquisa/?q="
        self.ua = UserAgent()

    def search(self, query: str) -> list[Product]:
        url = f"{self.base_url}{query}"
        headers = {'User-Agent': self.ua.random}
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'lxml')
            
            products = []
            # Based on inspection, looking for product-tile. 
            # Note: Pingo Doce might be Client-Side Rendered (CSR).
            tiles = soup.select('.product-tile')
            
            if not tiles:
                # print("Warning: No product tiles found for Pingo Doce. Checking for Mercadao redirection or CSR.")
                pass

            for tile in tiles:
                try:
                    name_elem = tile.select_one('.product-name') or tile.select_one('.pwc-tile--description')
                    if not name_elem:
                        continue
                    name = name_elem.get_text(strip=True)
                    
                    price_elem = tile.select_one('.price')
                    if not price_elem:
                        continue
                        
                    price_text = price_elem.get_text(strip=True)
                    prices = re.findall(r'(\d+,\d{2})', price_text)
                    if not prices:
                        continue
                        
                    float_prices = [float(p.replace(',', '.')) for p in prices]
                    current_price = min(float_prices)
                    original_price = max(float_prices) if len(float_prices) > 1 else None

                    link_elem = tile.find('a')
                    link = link_elem['href'] if link_elem else url
                    if not link.startswith('http'):
                        link = "https://www.pingodoce.pt" + link

                    products.append(Product(
                        name=name,
                        price=current_price,
                        original_price=original_price,
                        store=self.store_name,
                        url=link
                    ))
                except Exception:
                    continue
            
            return products

        except Exception as e:
            print(f"Error scraping Pingo Doce: {e}")
            return []
