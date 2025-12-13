import pandas as pd
from textblob import TextBlob
import re

class CommentProcessor:
    def to_dataframe(self, comments):
        return pd.DataFrame(comments)

    def clean_dataframe(self, df):
        df["comment"] = df["comment"].astype(str)
        df["comment_clean"] = df["comment"].apply(self.clean_text)
        return df

    def clean_text(self, text):
        text = text.lower()
        text = re.sub(r"http\S+", "", text)
        text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
        return text.strip()

    def analyze_sentiment(self, df):
        # numeric score → DB column sentiment (REAL)
        df["sentiment"] = df["comment_clean"].apply(
            lambda x: TextBlob(x).sentiment.polarity
        )

        # label → DB column polarity (TEXT)
        df["polarity"] = df["sentiment"].apply(self._label_sentiment)

        return df

    def _label_sentiment(self, score):
        if score > 0.1:
            return "positive"
        elif score < -0.1:
            return "negative"
        return "neutral"
