import csv
import json
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def scrape_quotes(max_pages: int = 5):
    quotes = []
    page_url = "/"

    while page_url and len({q["page"] for q in quotes}) < max_pages:
        response = requests.get(f"{BASE_URL}{page_url}", timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for card in soup.select(".quote"):
            text = card.select_one(".text").get_text(strip=True)
            author = card.select_one(".author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in card.select(".tags .tag")]
            quotes.append(
                {
                    "text": text,
                    "author": author,
                    "tags": tags,
                    "page": page_url,
                }
            )

        next_btn = soup.select_one(".next > a")
        page_url = next_btn["href"] if next_btn else None

    return quotes


def save_outputs(quotes):
    json_path = OUTPUT_DIR / "quotes.json"
    csv_path = OUTPUT_DIR / "quotes.csv"

    json_path.write_text(json.dumps(quotes, indent=2, ensure_ascii=False), encoding="utf-8")

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author", "tags", "page"])
        writer.writeheader()
        for q in quotes:
            writer.writerow({**q, "tags": ", ".join(q["tags"])})

    return json_path, csv_path


if __name__ == "__main__":
    data = scrape_quotes(max_pages=5)
    json_path, csv_path = save_outputs(data)
    print(f"Scraped {len(data)} quotes")
    print(f"JSON: {json_path}")
    print(f"CSV: {csv_path}")
