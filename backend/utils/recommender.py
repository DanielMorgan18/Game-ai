from typing import List, Dict
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class Recommender:
    def __init__(self, df: pd.DataFrame):
        # expect columns: title, genre, tags, description, platforms, multiplayer, price, popularity
        self.df = df.fillna("")
        self.df["features"] = (
            self.df["genre"].astype(str) + " " +
            self.df["tags"].astype(str) + " " +
            self.df["description"].astype(str) + " " +
            self.df["platforms"].astype(str) + " " +
            self.df["multiplayer"].astype(str) + " " +
            self.df["price"].astype(str)
        )
        self.vectorizer = TfidfVectorizer(stop_words="english", min_df=1)
        self.matrix = self.vectorizer.fit_transform(self.df["features"])

    def search(self, feature_text: str, k: int = 6) -> List[Dict]:
        if not feature_text.strip():
            # cold start: return by popularity
            top = self.df.sort_values("popularity", ascending=False).head(k)
            return top.to_dict(orient="records")
        q = self.vectorizer.transform([feature_text])
        sims = cosine_similarity(q, self.matrix).ravel()
        idx = sims.argsort()[::-1][:k]
        out = self.df.iloc[idx].copy()
        out["relevance"] = [float(sims[i]) for i in idx]
        return out.to_dict(orient="records")
