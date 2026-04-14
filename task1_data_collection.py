import json
import os
import time
from datetime import datetime

import requests


TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL_TEMPLATE = "https://hacker-news.firebaseio.com/v0/item/{id}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}
REQUEST_TIMEOUT = 8
MAX_TOP_IDS = 500
MAX_PER_CATEGORY = 25


# Category keywords are checked case-insensitively in story titles.
CATEGORY_KEYWORDS = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"],
}


def fetch_top_story_ids():
    """Fetch the first MAX_TOP_IDS top-story IDs from HackerNews."""
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        story_ids = response.json()
        if not isinstance(story_ids, list):
            print("Top stories response was not a list. Stopping.")
            return []
        return story_ids[:MAX_TOP_IDS]
    except requests.RequestException as exc:
        print(f"Failed to fetch top story IDs: {exc}")
        return []


def fetch_story_item(story_id):
    """Fetch a single story item by ID. Returns None on failure."""
    url = ITEM_URL_TEMPLATE.format(id=story_id)
    try:
        response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        print(f"Failed to fetch story {story_id}: {exc}")
        return None


def fetch_story_pool(story_ids):
    """Fetch story payloads once so they can be reused across category loops."""
    story_pool = []
    for story_id in story_ids:
        story = fetch_story_item(story_id)
        if story and isinstance(story, dict):
            story_pool.append(story)
    return story_pool


def title_matches_category(title, keywords):
    """Return True if any keyword appears in title (case-insensitive)."""
    lower_title = title.lower()
    return any(keyword.lower() in lower_title for keyword in keywords)


def collect_stories():
    """Collect up to MAX_PER_CATEGORY stories for each configured category."""
    top_story_ids = fetch_top_story_ids()
    if not top_story_ids:
        return []

    story_pool = fetch_story_pool(top_story_ids)
    if not story_pool:
        return []

    collected_stories = []
    counts_by_category = {category: 0 for category in CATEGORY_KEYWORDS}
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for category, keywords in CATEGORY_KEYWORDS.items():
        for story in story_pool:
            if counts_by_category[category] >= MAX_PER_CATEGORY:
                break

            title = story.get("title")
            if not title or not isinstance(title, str):
                continue

            if not title_matches_category(title, keywords):
                continue

            # Save only the required fields for Task 1 output.
            collected_stories.append(
                {
                    "post_id": story.get("id"),
                    "title": title,
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": timestamp,
                }
            )
            counts_by_category[category] += 1

        # Required delay between each category loop.
        time.sleep(2)

    return collected_stories


def save_stories_to_json(stories):
    """Write collected stories to data/trends_YYYYMMDD.json."""
    os.makedirs("data", exist_ok=True)
    date_stamp = datetime.now().strftime("%Y%m%d")
    file_path = os.path.join("data", f"trends_{date_stamp}.json")

    with open(file_path, "w", encoding="utf-8") as output_file:
        json.dump(stories, output_file, ensure_ascii=False, indent=2)

    print(f"Collected {len(stories)} stories. Saved to {file_path}")


def main():
    stories = collect_stories()
    save_stories_to_json(stories)


if __name__ == "__main__":
    main()
