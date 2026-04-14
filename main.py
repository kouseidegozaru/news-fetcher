from Source.fetch.news_fetcher import GDELTNewsFetcher

def main():
    keywords = ["climate change", "global warming", "carbon emissions"]
    news_fetcher = GDELTNewsFetcher(keywords=keywords)
    try:
        news_data = news_fetcher.fetch()
        print(f"Fetched {len(news_data)} news items")
    except Exception as e:
        print(f"Error fetching news: {e}")

if __name__ == "__main__":
    main()