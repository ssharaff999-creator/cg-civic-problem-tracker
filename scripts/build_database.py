#!/usr/bin/env python3
"""
Joins raw/articles_<date>.json with a classify_<date>.py CLASSIFICATION dict,
appends new rows to data/problems.xlsx, and regenerates dashboard/data.js.

Usage: python3 build_database.py 2026-12-01
"""
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "raw"
DATA_DIR = PROJECT_ROOT / "data"
DASHBOARD_DIR = PROJECT_ROOT / "docs"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
XLSX_PATH = DATA_DIR / "problems.xlsx"

COLUMNS = [
    "date", "district", "category", "theme", "severity",
    "is_civic_problem", "headline_hi", "summary_en", "url", "fetched_at",
]


def slug_from_url(url: str) -> str:
    tail = url.rstrip("/").rsplit("/", 1)[-1]
    if tail.endswith(".html"):
        tail = tail[:-5]
    return tail


def load_classification(date_str: str):
    """Returns (classification_dict_or_None, used_auto_fallback: bool).
    If scripts/classify_<date>.py exists (a human/Claude review pass), use it.
    Otherwise return None and let the caller classify article-by-article with
    the zero-dependency keyword classifier in classify_auto.py.
    """
    mod_path = SCRIPTS_DIR / f"classify_{date_str}.py"
    if not mod_path.exists():
        print(f"No {mod_path} found -- falling back to scripts/classify_auto.py "
              f"(keyword-based, lower nuance). A manual/Claude review pass can "
              f"overwrite it later with a proper classify_{date_str}.py.", file=sys.stderr)
        return None, True
    spec = importlib.util.spec_from_file_location(f"classify_{date_str}", mod_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.CLASSIFICATION, False


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 build_database.py YYYY-MM-DD", file=sys.stderr)
        sys.exit(1)
    date_str = sys.argv[1]

    raw_path = RAW_DIR / f"articles_{date_str}.json"
    if not raw_path.exists():
        print(f"ERROR: {raw_path} not found. Run scrape_bhaskar.py first.", file=sys.stderr)
        sys.exit(1)
    articles = json.loads(raw_path.read_text(encoding="utf-8"))
    classification, used_auto = load_classification(date_str)
    if used_auto:
        from classify_auto import classify as auto_classify

    rows = []
    unclassified = []
    auto_classified_count = 0
    for art in articles:
        key = slug_from_url(art["url"])
        if used_auto:
            cls = auto_classify(art["headline_hi"])
            auto_classified_count += 1
        else:
            cls = classification.get(key)
        if cls is None:
            unclassified.append(art["url"])
            continue
        rows.append({
            "date": date_str,
            "district": art["district"],
            "category": cls["category"],
            "theme": cls["theme"],
            "severity": cls["severity"],
            "is_civic_problem": cls["is_civic_problem"],
            "headline_hi": art["headline_hi"],
            "summary_en": cls["summary_en"],
            "url": art["url"],
            "fetched_at": art["fetched_at"],
        })

    if unclassified:
        print(f"WARNING: {len(unclassified)} articles have no classification entry and were skipped:")
        for u in unclassified:
            print("  -", u)

    new_df = pd.DataFrame(rows, columns=COLUMNS)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if XLSX_PATH.exists():
        existing_df = pd.read_excel(XLSX_PATH)
        combined = pd.concat([existing_df, new_df], ignore_index=True)
        combined = combined.drop_duplicates(subset=["url"], keep="first")
    else:
        combined = new_df

    combined = combined.sort_values(["date", "district"]).reset_index(drop=True)
    combined.to_excel(XLSX_PATH, index=False)
    method_note = f"auto-classified ({auto_classified_count} via keyword rules)" if used_auto else "manually/Claude-classified"
    print(f"OK: wrote {len(combined)} total rows ({len(new_df)} from this run, {method_note}) to {XLSX_PATH}")

    build_dashboard_data(combined)


def build_dashboard_data(df: pd.DataFrame) -> None:
    problems = df[df["is_civic_problem"] == True].copy()  # noqa: E712

    by_category = Counter(problems["category"])
    by_district = Counter(problems["district"])
    by_theme = Counter(problems["theme"])
    by_date_category = defaultdict(Counter)
    for _, r in problems.iterrows():
        by_date_category[r["date"]][r["category"]] += 1

    recurring_themes = [
        {"theme": t, "count": c, "category": problems[problems["theme"] == t]["category"].iloc[0]}
        for t, c in by_theme.most_common() if c >= 2
    ]

    records = problems.sort_values("date", ascending=False).to_dict(orient="records")

    payload = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "total_articles_seen": int(len(df)),
        "total_civic_problems": int(len(problems)),
        "date_range": [df["date"].min(), df["date"].max()] if len(df) else [],
        "by_category": by_category.most_common(),
        "by_district": by_district.most_common(20),
        "by_theme": by_theme.most_common(),
        "by_date_category": {d: dict(c) for d, c in by_date_category.items()},
        "recurring_themes": recurring_themes,
        "records": records,
    }

    DASHBOARD_DIR.mkdir(parents=True, exist_ok=True)
    data_js = DASHBOARD_DIR / "data.js"
    data_js.write_text(
        "window.DASHBOARD_DATA = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    print(f"OK: wrote dashboard data ({len(problems)} civic problems) to {data_js}")


if __name__ == "__main__":
    main()
