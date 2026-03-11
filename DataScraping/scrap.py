from gnews import GNews
import pandas as pd
import time

google_news = GNews(
    language='en',
    country='US',
    max_results=100,  # max per topic
    period='7d'       # last 7 days
)

topics = [
    # Economy
    "economy", "recession", "unemployment", "trade war", "federal reserve",
    
    # Technology
    "technology", "cybersecurity", "electric vehicles", "renewable energy", "space",
    
    # Health
    "healthcare", "mental health", "pandemic", "vaccine", "cancer research",
    
    # Environment
    "climate change", "natural disaster", "pollution", "deforestation", "global warming",
    
    # Politics
    "geopolitics", "war", "elections", "human rights", "terrorism",
    
    # Society
    "education", "poverty", "gender equality", "immigration", "social media"
]

all_news = []

for topic in topics:
    print(f"Scraping: {topic}")
    articles = google_news.get_news(topic)
    
    for article in articles:
        all_news.append({
            "topic": topic,
            "title": article["title"],
            "url": article["url"],
            "published": article["published date"],
            "publisher": article["publisher"]["title"]
        })
    
    time.sleep(3)  # be respectful

df = pd.DataFrame(all_news)
df.drop_duplicates(subset="title", inplace=True)  # remove duplicates
print(f"Total articles: {len(df)}")
df.to_csv("news_500.csv", index=False)