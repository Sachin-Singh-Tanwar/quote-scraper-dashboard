# Quote Scraper Dashboard

A small demo project that scrapes public practice data from [quotes.toscrape.com](https://quotes.toscrape.com), saves structured output (JSON + CSV), and displays it in a local Flask dashboard.

![Quote Scraper Dashboard](screenshots/dashboard.png)

## What it demonstrates
- Python web scraping with `requests` + `BeautifulSoup`
- Structured data export (JSON/CSV)
- Simple local Flask dashboard with search/tag filtering
- Clean, runnable project structure for portfolio/demo use

## Project structure
```text
quote-scraper-dashboard/
  app.py
  scraper.py
  requirements.txt
  templates/
    index.html
  static/
    style.css
    app.js
  output/
    quotes.json   (generated)
    quotes.csv    (generated)
```

## Local run
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open: `http://127.0.0.1:5000`

## Scrape only (no dashboard)
```bash
python scraper.py
```

## Notes
- Target site is `quotes.toscrape.com`, a public sandbox site intended for scraping practice.
- This is a demo/portfolio project; no client data or private credentials are used.
