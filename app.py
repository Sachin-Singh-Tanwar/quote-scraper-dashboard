import json
from pathlib import Path

from flask import Flask, jsonify, render_template

from scraper import save_outputs, scrape_quotes

BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
DATA_FILE = OUTPUT_DIR / "quotes.json"

app = Flask(__name__)


def load_quotes():
    if not DATA_FILE.exists():
        quotes = scrape_quotes(max_pages=3)
        save_outputs(quotes)
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


@app.route("/")
def index():
    quotes = load_quotes()
    authors = sorted({q["author"] for q in quotes})
    tags = sorted({t for q in quotes for t in q["tags"]})
    return render_template(
        "index.html",
        quotes=quotes,
        authors=authors,
        tags=tags,
        total_quotes=len(quotes),
        total_authors=len(authors),
        total_tags=len(tags),
    )


@app.route("/api/quotes")
def api_quotes():
    return jsonify(load_quotes())


@app.route("/api/refresh", methods=["POST"])
def refresh():
    quotes = scrape_quotes(max_pages=5)
    save_outputs(quotes)
    return jsonify({"status": "ok", "count": len(quotes)})


if __name__ == "__main__":
    app.run(debug=True)
