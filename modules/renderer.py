"""
Author: Rosie Domenech
Module: renderer.py
Description: Generates a polished HTML security digest report.
"""

from datetime import datetime, timezone
from modules.sources import CATEGORY_COLORS, PRIORITY_BADGE


def _category_badge(category: str) -> str:
    color = CATEGORY_COLORS.get(category, "#6b7280")
    return f'<span style="background:{color};color:#fff;padding:2px 8px;border-radius:12px;font-size:11px;font-weight:600;letter-spacing:0.5px">{category.upper()}</span>'


def _priority_icon(priority: str) -> str:
    icon, _ = PRIORITY_BADGE.get(priority, ("⚪", "#9ca3af"))
    return icon


def _article_card(article: dict) -> str:
    pub = article["published"].strftime("%b %d, %Y %H:%M UTC")
    return f"""
    <div class="card">
      <div class="card-header">
        <div class="card-meta">
          {_category_badge(article['category'])}
          <span class="source-name">{_priority_icon(article['priority'])} {article['source']}</span>
          <span class="pub-date">{pub}</span>
        </div>
        <a href="{article['url']}" target="_blank" class="card-title">{article['title']}</a>
      </div>
      <div class="card-body">
        <div class="ai-label">🤖 AI Summary</div>
        <p class="ai-summary">{article['ai_summary']}</p>
      </div>
      <div class="card-footer">
        <a href="{article['url']}" target="_blank" class="read-more">Read full article →</a>
      </div>
    </div>"""


def render_html(articles: list, output_path: str, max_age_days: int):
    now = datetime.now(timezone.utc)
    date_str = now.strftime("%A, %B %d, %Y")
    generated_str = now.strftime("%Y-%m-%d %H:%M UTC")

    # Group by category
    categories = {}
    for article in articles:
        cat = article["category"]
        categories.setdefault(cat, []).append(article)

    # Build sections
    sections_html = ""
    for cat, cat_articles in categories.items():
        color = CATEGORY_COLORS.get(cat, "#6b7280")
        cards_html = "".join(_article_card(a) for a in cat_articles)
        sections_html += f"""
        <section class="category-section">
          <div class="category-header" style="border-left: 4px solid {color}">
            <h2 style="color:{color}">{cat}</h2>
            <span class="article-count">{len(cat_articles)} article{"s" if len(cat_articles) != 1 else ""}</span>
          </div>
          {cards_html}
        </section>"""

    no_content = ""
    if not articles:
        no_content = '<div class="no-content">No new articles found in the last 24 hours. Try increasing --days.</div>'

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Security Digest — {date_str}</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: #0f172a;
      color: #e2e8f0;
      line-height: 1.6;
    }}
    .header {{
      background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
      border-bottom: 1px solid #334155;
      padding: 40px 0 30px;
      text-align: center;
    }}
    .header-inner {{ max-width: 860px; margin: 0 auto; padding: 0 20px; }}
    .header h1 {{
      font-size: 2rem;
      font-weight: 800;
      background: linear-gradient(90deg, #38bdf8, #818cf8);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 6px;
    }}
    .header-sub {{ color: #64748b; font-size: 0.9rem; }}
    .header-date {{ color: #94a3b8; font-size: 1.1rem; margin: 8px 0; font-weight: 500; }}
    .stats-bar {{
      display: flex;
      justify-content: center;
      gap: 30px;
      margin-top: 20px;
      flex-wrap: wrap;
    }}
    .stat {{
      text-align: center;
    }}
    .stat-number {{ font-size: 1.5rem; font-weight: 700; color: #38bdf8; }}
    .stat-label {{ font-size: 0.75rem; color: #64748b; text-transform: uppercase; letter-spacing: 1px; }}
    .container {{ max-width: 860px; margin: 0 auto; padding: 30px 20px; }}
    .category-section {{ margin-bottom: 40px; }}
    .category-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 16px;
      background: #1e293b;
      border-radius: 8px;
      margin-bottom: 16px;
    }}
    .category-header h2 {{ font-size: 1rem; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; }}
    .article-count {{ font-size: 0.8rem; color: #64748b; }}
    .card {{
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 10px;
      margin-bottom: 16px;
      overflow: hidden;
      transition: border-color 0.2s;
    }}
    .card:hover {{ border-color: #38bdf8; }}
    .card-header {{ padding: 16px 20px 10px; }}
    .card-meta {{
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 10px;
      flex-wrap: wrap;
    }}
    .source-name {{ font-size: 0.8rem; color: #94a3b8; font-weight: 500; }}
    .pub-date {{ font-size: 0.75rem; color: #64748b; margin-left: auto; }}
    .card-title {{
      display: block;
      font-size: 1rem;
      font-weight: 600;
      color: #e2e8f0;
      text-decoration: none;
      line-height: 1.4;
    }}
    .card-title:hover {{ color: #38bdf8; }}
    .card-body {{ padding: 0 20px 12px; }}
    .ai-label {{ font-size: 0.7rem; color: #818cf8; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 6px; }}
    .ai-summary {{ font-size: 0.875rem; color: #94a3b8; line-height: 1.6; }}
    .card-footer {{ padding: 10px 20px; border-top: 1px solid #334155; }}
    .read-more {{ font-size: 0.8rem; color: #38bdf8; text-decoration: none; font-weight: 500; }}
    .read-more:hover {{ text-decoration: underline; }}
    .no-content {{
      text-align: center;
      padding: 60px 20px;
      color: #64748b;
      font-size: 1rem;
    }}
    .footer {{
      text-align: center;
      padding: 30px 20px;
      color: #475569;
      font-size: 0.8rem;
      border-top: 1px solid #1e293b;
    }}
  </style>
</head>
<body>
  <div class="header">
    <div class="header-inner">
      <h1>🛡️ Security Digest</h1>
      <div class="header-date">{date_str}</div>
      <div class="header-sub">AI-powered threat intelligence digest · Generated {generated_str}</div>
      <div class="stats-bar">
        <div class="stat">
          <div class="stat-number">{len(articles)}</div>
          <div class="stat-label">Articles</div>
        </div>
        <div class="stat">
          <div class="stat-number">{len(categories)}</div>
          <div class="stat-label">Categories</div>
        </div>
        <div class="stat">
          <div class="stat-number">{max_age_days}d</div>
          <div class="stat-label">Lookback</div>
        </div>
        <div class="stat">
          <div class="stat-number">{sum(1 for a in articles if a['priority'] == 'high')}</div>
          <div class="stat-label">High Priority</div>
        </div>
      </div>
    </div>
  </div>
  <div class="container">
    {no_content}
    {sections_html}
  </div>
  <div class="footer">
    Security Digest · Authored by Rosie Domenech · Powered by Claude AI + open threat intel feeds<br>
    For informational purposes only. Always verify with primary sources.
  </div>
</body>
</html>"""

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\n✅ Digest saved to: {output_path}")
