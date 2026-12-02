import pandas as pd
kolom_identitas = ["track_name", "track_artist", "track_album_name"]

def preprocessing(df):
    df_clean = df.copy()

    # missing values
    df_clean = df_clean.dropna(subset=kolom_identitas)

    # tempo tidak valid (tempo = 0)
    df_clean = df_clean[df_clean["tempo"] != 0]

    # standardisasi genre & subgenre
    for kol in ["playlist_genre", "playlist_subgenre"]:
        df_clean[kol] = df_clean[kol].str.strip().str.lower()

    # konversi tanggal rilis ke datetime
    df_clean["track_album_release_date"] = pd.to_datetime(
        df_clean["track_album_release_date"], format="mixed", errors="coerce"
    )

    return df_clean.reset_index(drop=True)
