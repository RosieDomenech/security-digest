"""
Author: Rosie Domenech
Module: summarizer.py
Description: Uses Anthropic Claude to generate concise AI summaries of security articles.
"""

import os
import anthropic


def summarize_articles(articles: list) -> list:
    """
    Enrich each article with an AI-generated summary.
    Falls back to original summary if API key is not set.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("  ⚠️  ANTHROPIC_API_KEY not set — skipping AI summaries")
        for article in articles:
            article["ai_summary"] = article["summary"]
        return articles

    client = anthropic.Anthropic(api_key=api_key)

    for i, article in enumerate(articles):
        print(f"  🤖 Summarizing ({i+1}/{len(articles)}): {article['title'][:60]}...")
        try:
            prompt = f"""You are a cybersecurity analyst writing a daily digest for security professionals.

Summarize this article in 2-3 sentences. Be direct and technical. Highlight:
- What happened or what the threat is
- Who is affected
- What action (if any) should be taken

Title: {article['title']}
Source: {article['source']}
Content: {article['summary']}

Respond with only the summary — no preamble, no labels."""

            message = client.messages.create(
                model="claude-opus-4-5",
                max_tokens=200,
                messages=[{"role": "user", "content": prompt}]
            )
            article["ai_summary"] = message.content[0].text.strip()
        except Exception as e:
            print(f"      ⚠️  AI summary failed: {e}")
            article["ai_summary"] = article["summary"]

    return articles
