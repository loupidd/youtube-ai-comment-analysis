import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

try:
    from wordcloud import WordCloud
    WORDCLOUD_AVAILABLE = True
except ImportError:
    WORDCLOUD_AVAILABLE = False


DB_NAME = "youtube_ai_analysis"


def load_data():
    conn = psycopg2.connect(dbname=DB_NAME)

    query = """
    SELECT
        c.name AS creator,
        cm.comment,
        cm.sentiment,
        cm.polarity
    FROM comments cm
    JOIN videos v ON cm.video_id = v.id
    JOIN creators c ON v.creator_id = c.id
    """

    df = pd.read_sql(query, conn)
    conn.close()

    # Basic cleaning
    df["comment"] = df["comment"].astype(str)
    df["comment_clean"] = (
        df["comment"]
        .str.lower()
        .str.replace(r"http\S+", "", regex=True)
        .str.replace(r"[^a-zA-Z0-9\s]", "", regex=True)
        .str.strip()
    )

    return df



def plot_sentiment_distribution(df):
    sentiment_counts = df.groupby(["creator", "sentiment"]).size().unstack()

    sentiment_counts.plot(kind="bar")
    plt.title("Distribusi Sentimen Komentar per Content Creator")
    plt.xlabel("Content Creator")
    plt.ylabel("Jumlah Komentar")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def plot_average_polarity(df):
    print("\nPlotting average polarity...")

    avg_polarity = df.groupby("creator")["sentiment"].mean()

    avg_polarity.plot(kind="bar")
    plt.title("Average Sentiment Polarity per Creator")
    plt.xlabel("Creator")
    plt.ylabel("Average Polarity (-1 to 1)")
    plt.tight_layout()
    plt.show()



def plot_top_words(df, top_n=10):
    for creator in df["creator"].unique():
        text = " ".join(df[df["creator"] == creator]["comment_clean"])
        words = text.split()

        counter = Counter(words)
        most_common = counter.most_common(top_n)

        if not most_common:
            continue

        labels, values = zip(*most_common)

        plt.figure()
        plt.bar(labels, values)
        plt.title(f"Top {top_n} Kata Paling Sering Muncul ({creator})")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


def plot_wordcloud(df):
    if not WORDCLOUD_AVAILABLE:
        print("WordCloud tidak terinstall, dilewati.")
        return

    for creator in df["creator"].unique():
        text = " ".join(df[df["creator"] == creator]["comment_clean"])

        wc = WordCloud(
            width=800,
            height=400,
            background_color="white"
        ).generate(text)

        plt.figure(figsize=(10, 5))
        plt.imshow(wc, interpolation="bilinear")
        plt.axis("off")
        plt.title(f"WordCloud Komentar - {creator}")
        plt.show()


def main():
    print("Loading data from PostgreSQL...")
    df = load_data()
    print(df.head())
    print("Data loaded:", len(df), "rows")

    print("\nPlotting sentiment distribution...")
    plot_sentiment_distribution(df)

    print("\nPlotting average polarity...")
    plot_average_polarity(df)

    print("\nPlotting top words...")
    plot_top_words(df)

    print("\nPlotting wordcloud (optional)...")
    plot_wordcloud(df)


if __name__ == "__main__":
    main()
