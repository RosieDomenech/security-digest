"""
Author: Rosie Domenech
Module: fetcher.py
Description: Fetches and parses RSS/Atom feeds from security sources.
"""

import feedparser
import requests
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime


def _parse_date(entry) -> datetime:
    """Try to extract a publish date from a feed entry."""
    for field in ["published", "updated", "created"]:
        raw = entry.get(f"{field}_parsed") or entry.get(field)
        if raw:
            try:
                if isinstance(raw, str):
                    return parsedate_to_datetime(raw).replace(tzinfo=timezone.utc)
                # time.struct_time
                return datetime(*raw[:6], tzinfo=timezone.utc)
            except Exception:
                pass
    return datetime.now(timezone.utc)


def fetch_feed(source: dict, max_age_days: int = 1, max_items: int = 5) -> list:
    """
    Fetch a single RSS/Atom feed and return recent articles.
    """
    cutoff = datetime.now(timezone.utc) - timedelta(days=max_age_days)
    articles = []

    try:
        feed = feedparser.parse(source["url"])
        for entry in feed.entries[:20]:
            pub_date = _parse_date(entry)
            if pub_date < cutoff:
                continue

            # Clean up summary
            summary = entry.get("summary", entry.get("description", ""))
            # Strip basic HTML tags
            import re
            summary = re.sub(r"<[^>]+>", " ", summary).strip()
            summary = re.sub(r"\s+", " ", summary)[:800]

            articles.append({
                "title": entry.get("title", "Untitled").strip(),
                "url": entry.get("link", "#"),
                "summary": summary,
                "published": pub_date,
                "source": source["name"],
                "category": source["category"],
                "priority": source["priority"],
            })

            if len(articles) >= max_items:
                break

    except Exception as e:
        print(f"  ⚠️  Failed to fetch {source['name']}: {e}")

    return articles


def fetch_all_feeds(sources: list, max_age_days: int = 1, max_items: int = 5) -> list:
    """Fetch all feeds and return a combined, sorted list of articles."""
    all_articles = []
    for source in sources:
        print(f"  📡 Fetching {source['name']}...")
        articles = fetch_feed(source, max_age_days, max_items)
        print(f"      → {len(articles)} new article(s)")
        all_articles.extend(articles)

    # Sort by priority then date
    priority_order = {"high": 0, "medium": 1, "low": 2}
    all_articles.sort(key=lambda x: (priority_order.get(x["priority"], 9), -x["published"].timestamp()))
    return all_articles
