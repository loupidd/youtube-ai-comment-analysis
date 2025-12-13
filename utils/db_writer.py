import psycopg2

DB_NAME = "youtube_ai_analysis"

def insert_data(df, creator, video_url):
    conn = psycopg2.connect(f"dbname={DB_NAME}")
    cur = conn.cursor()

    # Insert creator (idempotent)
    cur.execute(
        "INSERT INTO creators (name) VALUES (%s) ON CONFLICT DO NOTHING",
        (creator,)
    )
    cur.execute("SELECT id FROM creators WHERE name=%s", (creator,))
    creator_id = cur.fetchone()[0]

    # Insert video (idempotent)
    cur.execute(
        """
        INSERT INTO videos (creator_id, video_url)
        VALUES (%s, %s)
        ON CONFLICT (video_url) DO NOTHING
        RETURNING id
        """,
        (creator_id, video_url)
    )

    result = cur.fetchone()
    if result:
        video_id = result[0]
    else:
        cur.execute("SELECT id FROM videos WHERE video_url=%s", (video_url,))
        video_id = cur.fetchone()[0]

    # Insert comments
    for _, row in df.iterrows():
        cur.execute(
            """
            INSERT INTO comments (video_id, author, comment, sentiment, polarity)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                video_id,
                row["author"],
                row["comment"],
                float(row["sentiment"]) if row["sentiment"] is not None else 0.0,
                row["polarity"]
            )
        )

    conn.commit()
    cur.close()
    conn.close()
