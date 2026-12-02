import pandas as pd

required_columns = [
    "track_id", "track_name", "track_artist", "track_popularity",
    "track_album_id", "track_album_name", "track_album_release_date",
    "playlist_name", "playlist_id", "playlist_genre", "playlist_subgenre",
    "danceability", "energy", "key", "loudness", "mode", "speechiness",
    "acousticness", "instrumentalness", "liveness", "valence", "tempo",
    "duration_ms",
]
kolom_identitas = ["track_name", "track_artist", "track_album_name"]
fitur_0_1 = ["danceability", "energy", "speechiness", "acousticness",
             "instrumentalness", "liveness", "valence"]
genre_valid = {"pop", "rap", "rock", "latin", "r&b", "edm"}


def _hasil(nama, lulus, detail):
    return {"check": nama, "status": "PASS" if lulus else "FAIL", "detail": detail}


def run_validation(df, genre_analysis=None):
    hasil = []

    # 1. Kolom wajib ada
    hilang = [c for c in required_columns if c not in df.columns]
    hasil.append(_hasil("Kolom wajib ada", not hilang,
                        "semua 23 kolom ada" if not hilang else f"kolom hilang: {hilang}"))

    # 2. Tipe data benar
    num_cols = fitur_0_1 + ["track_popularity", "loudness", "tempo",
                            "duration_ms", "key", "mode"]
    bukan_num = [c for c in num_cols if not pd.api.types.is_numeric_dtype(df[c])]
    tgl_ok = pd.api.types.is_datetime64_any_dtype(df["track_album_release_date"])
    hasil.append(_hasil("Tipe data benar", not bukan_num and tgl_ok,
                        f"kolom non-numerik: {bukan_num}; tanggal datetime: {tgl_ok}"))

    # 3. Tidak ada missing pada metadata identitas
    n_miss = int(df[kolom_identitas].isnull().sum().sum())
    hasil.append(_hasil("Tidak ada missing pada metadata identitas", n_miss == 0,
                        f"{n_miss} nilai kosong"))

    # 4. Fitur audio dalam rentang [0, 1]
    di_luar = int(((df[fitur_0_1] < 0) | (df[fitur_0_1] > 1)).sum().sum())
    hasil.append(_hasil("Fitur audio dalam rentang [0, 1]", di_luar == 0,
                        f"{di_luar} nilai di luar rentang"))

    # 5. popularity 0-100, key 0-11, mode 0/1
    salah = int((~df["track_popularity"].between(0, 100)).sum()
                + (~df["key"].between(0, 11)).sum()
                + (~df["mode"].isin([0, 1])).sum())
    hasil.append(_hasil("popularity 0-100, key 0-11, mode 0/1", salah == 0,
                        f"{salah} nilai tidak valid"))

    # 6. tempo > 0 dan duration_ms > 0
    n_tempo = int((df["tempo"] <= 0).sum() + (df["duration_ms"] <= 0).sum())
    hasil.append(_hasil("tempo > 0 dan duration_ms > 0",
