import requests
import time
import json
import os
from datetime import datetime

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

headers = {"User-Agent": "TrendPulse/1.0"}

categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}
print("Starting data collection...")

def get_category(title):
    title = title.lower()
    for cat, words in categories.items():
        for w in words:
            if w in title:
                return cat
    return "other"

try:
    res = requests.get(TOP_STORIES_URL, headers=headers)
    ids = res.json()[:500]
except:
    ids = []

posts = []

for sid in ids:
    try:
        r = requests.get(ITEM_URL.format(sid), headers=headers)
        d = r.json()

        if d and "title" in d:
            post = {
                "post_id": d.get("id"),
                "title": d.get("title"),
                "subreddit": get_category(d["title"]),
                "score": d.get("score", 0),
                "num_comments": d.get("descendants", 0),
                "author": d.get("by"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            posts.append(post)
    except:
        continue

# limit 25 per category
final = []
count = {k: 0 for k in categories}

for p in posts:
    c = p["subreddit"]
    if c in count and count[c] < 25:
        final.append(p)
        count[c] += 1
    print("Processing ID:", sid)
os.makedirs("data", exist_ok=True)
file = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

with open(file, "w") as f:
    json.dump(final, f, indent=4)

print("Saved:", file)
print("Total posts collected:", len(final))