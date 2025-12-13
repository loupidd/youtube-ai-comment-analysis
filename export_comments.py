import os

def export_comments_per_creator(df):
    # Folder output
    os.makedirs("comments_by_creator", exist_ok=True)

    for creator in df["creator"].unique():
        comments = df[df["creator"] == creator]["comment_clean"].tolist()
        filename = f"comments_by_creator/{creator.replace(' ', '_')}.txt"

        with open(filename, "w", encoding="utf-8") as f:
            for c in comments:
                f.write(c + "\n")

    print("Semua komentar berhasil diekspor per creator di folder 'comments_by_creator'")


def main():
    from analysis_visualization import load_data  #import load_data function
    print("Loading data...")
    df = load_data()
    export_comments_per_creator(df)


if __name__ == "__main__":
    main()
