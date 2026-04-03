#!/usr/bin/env python3
"""
Security Digest
Author: Rosie Domenech
Date: April 2026
Description: AI-powered daily cybersecurity news digest.
             Pulls from 12+ threat intel feeds, summarizes with Claude,
             and generates a polished HTML report.
"""

import argparse
import os
from datetime import datetime
from modules.sources import FEEDS
from modules.fetcher import fetch_all_feeds
from modules.summarizer import summarize_articles
from modules.renderer import render_html


def main():
    parser = argparse.ArgumentParser(
        description="🛡️ Security Digest — AI-powered daily threat intel report"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output HTML file path (default: digest_YYYY-MM-DD.html)"
    )
    parser.add_argument(
        "--days", "-d",
        type=int, default=1,
        help="How many days back to look for articles (default: 1)"
    )
    parser.add_argument(
        "--max-per-feed", "-m",
        type=int, default=5,
        help="Max articles per feed (default: 5)"
    )
    parser.add_argument(
        "--no-ai",
        action="store_true",
        help="Skip AI summarization (faster, no API key needed)"
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="Open the digest in your browser after generating"
    )

    args = parser.parse_args()

    date_str = datetime.now().strftime("%Y-%m-%d")
    output_path = args.output or f"digest_{date_str}.html"

    print(f"\n🛡️  Security Digest Generator")
    print(f"{'='*45}")
    print(f"📅 Date      : {date_str}")
    print(f"📆 Lookback  : {args.days} day(s)")
    print(f"📰 Feeds     : {len(FEEDS)}")
    print(f"🤖 AI summaries: {'disabled' if args.no_ai else 'enabled'}")
    print(f"{'='*45}\n")

    print("📡 Fetching feeds...\n")
    articles = fetch_all_feeds(FEEDS, max_age_days=args.days, max_items=args.max_per_feed)

    print(f"\n✅ {len(articles)} articles collected\n")

    if not args.no_ai and articles:
        print("🤖 Generating AI summaries...\n")
        articles = summarize_articles(articles)

    print(f"\n📝 Rendering HTML digest...")
    render_html(articles, output_path, args.days)

    print(f"🌐 Open in browser: file://{os.path.abspath(output_path)}\n")

    if args.open:
        import webbrowser
        webbrowser.open(f"file://{os.path.abspath(output_path)}")


if __name__ == "__main__":
    main()
