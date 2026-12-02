import pandas as pd


def add_release_year(df):
    df = df.copy()
    df["release_year"] = df["track_album_release_date"].dt.year
    return df


def build_genre_tables(df):
    """Mengembalikan (genre_popularity, genre_audio, genre_analysis)."""
    genre_popularity = df.groupby("playlist_genre").agg(
        mean_popularity=("track_popularity", "mean"),
        total_tracks=("track_id", "count"),
    ).reset_index()

    genre_audio = df.groupby("playlist_genre").agg(
        mean_danceability=("danceability", "mean"),
        mean_energy=("energy", "mean"),
        mean_valence=("valence", "mean"),
        mean_acousticness=("acousticness", "mean"),
    ).reset_index()

    genre_analysis = pd.merge(
        genre_popularity, genre_audio, on="playlist_genre", how="inner"
    )
    return genre_popularity, genre_audio, genre_analysis
