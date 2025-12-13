from utils.crawler import YoutubeCrawler
from utils.scraper import YouTubeScraper
from utils.data_processing import CommentProcessor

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

    all_comments = []

    for creator, urls in VIDEO_URLS.items():
        for url in urls:
            print(f"Crawling: {creator} | {url}")

            crawler.load_video(url)
            comments = scraper.extract_comments(limit=300)

            print(f"Extracted {len(comments)} comments")

            for comment in comments:
                comment["creator"] = creator
                all_comments.append(comment)

    if not all_comments:
        print("No comments extracted. Exiting.")
        return

    df = processor.to_dataframe(all_comments)
    df_cleaned = processor.clean_dataframe(df)
    df_sentiment = processor.analyze_sentiment(df_cleaned)

    df_sentiment.to_csv("youtube_comments_sentiment.csv", index=False)
    print("Pipeline completed. Results saved to youtube_comments_sentiment.csv")

if __name__ == "__main__":
    run_pipeline()
