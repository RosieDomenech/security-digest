"""
Author: Rosie Domenech
Module: sources.py
Description: Threat intel and security news feed definitions.
"""

FEEDS = [
    {
        "name": "CISA Alerts",
        "url": "https://www.cisa.gov/uscert/ncas/alerts.xml",
        "category": "Government",
        "priority": "high"
    },
    {
        "name": "CISA Current Activity",
        "url": "https://www.cisa.gov/uscert/ncas/current-activity.xml",
        "category": "Government",
        "priority": "high"
    },
    {
        "name": "US-CERT",
        "url": "https://www.cisa.gov/uscert/ncas/bulletins.xml",
        "category": "Government",
        "priority": "high"
    },
    {
        "name": "Krebs on Security",
        "url": "https://krebsonsecurity.com/feed/",
        "category": "Threat Intel",
        "priority": "high"
    },
    {
        "name": "Schneier on Security",
        "url": "https://www.schneier.com/feed/atom/",
        "category": "Threat Intel",
        "priority": "medium"
    },
    {
        "name": "The Hacker News",
        "url": "https://feeds.feedburner.com/TheHackersNews",
        "category": "News",
        "priority": "medium"
    },
    {
        "name": "Bleeping Computer",
        "url": "https://www.bleepingcomputer.com/feed/",
        "category": "News",
        "priority": "medium"
    },
    {
        "name": "Dark Reading",
        "url": "https://www.darkreading.com/rss.xml",
        "category": "News",
        "priority": "medium"
    },
    {
        "name": "SANS Internet Storm Center",
        "url": "https://isc.sans.edu/rssfeed_full.xml",
        "category": "Threat Intel",
        "priority": "high"
    },
    {
        "name": "SecurityWeek",
        "url": "https://feeds.feedburner.com/securityweek",
        "category": "News",
        "priority": "medium"
    },
    {
        "name": "Recorded Future Blog",
        "url": "https://www.recordedfuture.com/feed",
        "category": "Threat Intel",
        "priority": "high"
    },
    {
        "name": "Naked Security (Sophos)",
        "url": "https://nakedsecurity.sophos.com/feed/",
        "category": "News",
        "priority": "medium"
    },
]

CATEGORY_COLORS = {
    "Government": "#ef4444",
    "Threat Intel": "#f97316",
    "News": "#3b82f6",
}

PRIORITY_BADGE = {
    "high":   ("🔴", "#ef4444"),
    "medium": ("🟡", "#eab308"),
    "low":    ("🟢", "#22c55e"),
}
