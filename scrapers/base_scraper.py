from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Product:
    name: str
    price: float
    original_price: Optional[float]
    store: str
    url: str
    image_url: Optional[str] = None
    
    @property
    def is_promo(self) -> bool:
        return self.original_price is not None and self.price < self.original_price

class BaseScraper(ABC):
    def __init__(self, store_name: str):
        self.store_name = store_name

    @abstractmethod
    def search(self, query: str) -> List[Product]:
        """
        Search for products based on the query string.
        Returns a list of Product objects.
        """
        pass
