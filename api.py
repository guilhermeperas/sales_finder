from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from scrapers.continente import ContinenteScraper

app = FastAPI(title="Promo Scraper API")

# Allow CORS for local development (e.g., frontend on port 3000, backend on 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize scraper (can be done per request or globally)
continente_scraper = ContinenteScraper()

class ProductModel(BaseModel):
    name: str
    price: float
    original_price: Optional[float] = None
    store: str
    url: str
    image_url: Optional[str] = None
    is_promo: bool

@app.get("/")
def read_root():
    return {"message": "Welcome to the Promo Scraper API. Use /search?q=item to search."}

@app.get("/search", response_model=List[ProductModel])
def search_items(q: str):
    """
    Search for items in Continente.
    """
    if not q:
        raise HTTPException(status_code=400, detail="Query parameter 'q' is required")
    
    products = continente_scraper.search(q)
    
    # Convert dataclass to Pydantic model compatible dicts
    results = []
    for p in products:
        results.append(ProductModel(
            name=p.name,
            price=p.price,
            original_price=p.original_price,
            store=p.store,
            url=p.url,
            image_url=p.image_url,
            is_promo=p.is_promo
        ))
        
    return results

if __name__ == "__main__":
    import uvicorn
    # Listen on all interfaces so it's accessible externally if allowed
    uvicorn.run(app, host="0.0.0.0", port=8000)
