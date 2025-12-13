from utils.crawler import YoutubeCrawler
from utils.scraper import YouTubeScraper
from utils.data_processing import CommentProcessor
from utils.db_writer import insert_data

VIDEO_URLS = {
    "tech_with_tim": [
        "https://youtu.be/YESrXVkcCHY?si=FILzMDncFihtKFCZ",
    ],
    "two_minute_papers": [
        "https://youtu.be/97kQRYwL3P0?si=RPFP7FgfzF1BW3hs",
    ]
}

def run_pipeline():
    crawler = YoutubeCrawler()
    scraper = YouTubeScraper(crawler.driver)
    processor = CommentProcessor()

    for creator, urls in VIDEO_URLS.items():
        for url in urls:
            print(f"\nCrawling: {creator} | {url}")

            crawler.load_video(url)
            comments = scraper.extract_comments(limit=300)

            print(f"Extracted {len(comments)} comments")

            if not comments:
                print("No comments found, skipping.")
                continue

            # attach metadata
            for comment in comments:
                comment["creator"] = creator
                comment["video_url"] = url

            # processing pipeline
            df = processor.to_dataframe(comments)
            df_cleaned = processor.clean_dataframe(df)
            df_sentiment = processor.analyze_sentiment(df_cleaned)

            print(df_sentiment.columns)


            # persist to PostgreSQL
            insert_data(df_sentiment, creator, url)

    print("\nPipeline completed. Data successfully stored in PostgreSQL.")

if __name__ == "__main__":
    run_pipeline()
