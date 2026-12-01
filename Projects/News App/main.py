"""Search NewsAPI using a locally configured API key."""
import os

import requests


def search_news(query, api_key):
    response = requests.get(
        "https://newsapi.org/v2/everything",
        params={"q": query, "sortBy": "publishedAt", "apiKey": api_key},
        timeout=15,
    )
    response.raise_for_status()
    data = response.json()
    if data.get("status") != "ok":
        raise ValueError("The news provider could not complete this search.")
    return data.get("articles", [])


def main():
    api_key = os.environ.get("NEWSAPI_API_KEY")
    if not api_key:
        print("Set NEWSAPI_API_KEY in your environment before running this script.")
        return 1

    query = input("What would you like to search for? ").strip()
    if not query:
        print("Enter a non-empty search term.")
        return 1

    try:
        articles = search_news(query, api_key)
    except (requests.RequestException, ValueError):
        # Request exception text may include the URL and its API key.
        print("Unable to load news. Check your connection, API key, and provider quota.")
        return 1

    if not articles:
        print("No articles found.")
    for index, article in enumerate(articles, start=1):
        print(f"{index}. {article.get('title') or 'Untitled'}")
        print(article.get("url") or "")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
