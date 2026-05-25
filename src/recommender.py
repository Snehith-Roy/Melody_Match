import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

class MusicRecommender:
    def __init__(self, data_path="data/Songs.csv"):
        self.data_path = data_path
        self.df = None
        self.similarity_matrix = None
        self.columns = ["song", "artist", "language", "genre", "mood", "youtube_link"]
        self.load_and_prepare_data()

    def load_and_prepare_data(self):
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Dataset not found at {self.data_path}")
        
        self.df = pd.read_csv(self.data_path)
        
        self.df["song_clean"] = self.df["song"].astype(str).str.strip().str.lower()
        self.df["artist"] = self.df["artist"].astype(str).str.strip()
        self.df["language"] = self.df["language"].astype(str).str.strip()
        self.df["genre"] = self.df["genre"].astype(str).str.strip()
        self.df["mood"] = self.df["mood"].astype(str).str.strip()

        self.df["combined_text"] = (
            self.df["genre"] + " " +
            self.df["mood"] + " " +
            self.df["artist"] + " " +
            self.df["language"]
        )

        tfidf = TfidfVectorizer(stop_words="english")
        tfidf_matrix = tfidf.fit_transform(self.df["combined_text"])
        self.similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    def recommend(self, user_input, top_n=5):
        if not user_input or not user_input.strip():
            return pd.DataFrame(
                [["Please enter a song name", "", "", "", "", ""]],
                columns=self.columns
            )

        user_input = user_input.strip().lower()

        if user_input not in self.df["song_clean"].values:
            return pd.DataFrame(
                [[f"❌ '{user_input}' not found in dataset", "", "", "", "", ""]],
                columns=self.columns
            )

        idx = self.df[self.df["song_clean"] == user_input].index[0]

        similarity_scores = list(enumerate(self.similarity_matrix[idx]))
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

        recommendations = [
            i for i in similarity_scores if i[0] != idx
        ][:top_n]

        if len(recommendations) == 0:
            return pd.DataFrame(
                [["No recommendations available", "", "", "", "", ""]],
                columns=self.columns
            )

        result = self.df.iloc[[i[0] for i in recommendations]][self.columns]
        return result
