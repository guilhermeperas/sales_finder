@echo off
echo Starting Promo Scraper API...
echo API will be available at http://localhost:8000
echo Documentation at http://localhost:8000/docs
python -m uvicorn api:app --reload --host 0.0.0.0 --port 8000
pause
