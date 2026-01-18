# Promo Scraper

Vibe-coded scraper for supermarket promotions (currently focused on Continente).

## Project Structure

- **`api.py`**: FastAPI server entry point.
- **`main.py`**: CLI tool for scraping via terminal.
- **`run_api.bat`**: Helper script to start the API server.
- **`scrapers/`**: Package containing scraper modules.
    - `base_scraper.py`: Shared logic and data models.
    - `continente.py`: Continente specific scraper.
    - `pingodoce.py`: Pingo Doce scraper (Placeholder/WIP).

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Run API
Double-click `run_api.bat` or run:
```bash
python -m uvicorn api:app --reload
```
API Docs: http://localhost:8000/docs

### Run CLI
```bash
python main.py "product name"
```
