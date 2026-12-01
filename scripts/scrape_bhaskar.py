#!/usr/bin/env python3
"""
Scrapes the Dainik Bhaskar Chhattisgarh (AMP) news listing page and extracts
headline + URL + district for each article. Writes a dated JSON file to raw/
and logs fetch success/failure to logs/reliability_log.csv.

Usage: python3 scrape_bhaskar.py
"""
import re
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "raw"
LOG_FILE = PROJECT_ROOT / "logs" / "reliability_log.csv"

LISTING_URL = "https://www.bhaskar.com/amp/local/chhattisgarh/"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

ARTICLE_LINK_RE = re.compile(
    r'<a [^>]*href="(/local/chhattisgarh/([a-z-]+)/news/[a-z0-9-]+\.html)"[^>]*>(.*?)</a>',
    re.S,
)
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def log_reliability(method: str, status: str, detail: str, n_articles: int) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    is_new = not LOG_FILE.exists()
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["timestamp", "method", "status", "n_articles", "detail"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), method, status, n_articles, detail])


def fetch_direct() -> str:
    resp = requests.get(LISTING_URL, headers={"User-Agent": USER_AGENT}, timeout=20)
    resp.raise_for_status()
    return resp.text


def is_block_page(html: str) -> bool:
    signatures = ["access denied", "just a moment", "attention required", "checking your browser", "captcha"]
    lowered = html.lower()
    return any(sig in lowered for sig in signatures)


def extract_articles(html: str):
    seen = set()
    articles = []
    for href, district, inner in ARTICLE_LINK_RE.findall(html):
        if href in seen:
            continue
        seen.add(href)
        text = TAG_RE.sub(" ", inner)
        text = WS_RE.sub(" ", text).strip()
        if not text:
            continue
        articles.append(
            {
                "url": "https://www.bhaskar.com" + href,
                "district": district,
                "headline_hi": text,
                "fetched_at": datetime.now().isoformat(timespec="seconds"),
            }
        )
    return articles


def main():
    today = datetime.now().strftime("%Y-%m-%d")
    out_path = RAW_DIR / f"articles_{today}.json"

    try:
        html = fetch_direct()
    except Exception as exc:
        log_reliability("direct", "fail", f"request_error: {exc}", 0)
        print(f"DIRECT_FETCH_FAILED: {exc}", file=sys.stderr)
        sys.exit(1)

    if is_block_page(html):
        log_reliability("direct", "fail", "block_page_detected", 0)
        print("DIRECT_FETCH_BLOCKED: block-page signature found", file=sys.stderr)
        sys.exit(1)

    articles = extract_articles(html)

    if len(articles) < 5:
        log_reliability("direct", "fail", f"too_few_articles_{len(articles)}", len(articles))
        print(f"DIRECT_FETCH_WEAK: only {len(articles)} articles found", file=sys.stderr)
        sys.exit(1)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    # Merge with any existing same-day file instead of clobbering (script may run more than once/day)
    existing = []
    if out_path.exists():
        existing = json.loads(out_path.read_text(encoding="utf-8"))
    existing_urls = {a["url"] for a in existing}
    new_articles = [a for a in articles if a["url"] not in existing_urls]
    combined = existing + new_articles
    out_path.write_text(json.dumps(combined, ensure_ascii=False, indent=2), encoding="utf-8")

    log_reliability("direct", "success", f"total_on_page={len(articles)}_new={len(new_articles)}", len(articles))
    print(f"OK: {len(articles)} articles on page, {len(new_articles)} new, saved to {out_path}")


if __name__ == "__main__":
    main()
