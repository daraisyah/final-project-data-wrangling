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
    hasil.append(_hasil("tempo > 0 dan duration_ms > 0", n_tempo == 0,
                        f"{n_tempo} nilai tidak valid"))

    # 7. loudness wajar (loudness positif kecil dipertahankan sesuai keputusan Task B)
    n_loud = int((~df["loudness"].between(-60, 2)).sum())
    hasil.append(_hasil("loudness dalam [-60, 2] dB", n_loud == 0,
                        f"{n_loud} nilai di luar rentang"))

    # 8. Tidak ada exact duplicate
    n_dup = int(df.duplicated().sum())
    hasil.append(_hasil("Tidak ada exact duplicate", n_dup == 0,
                        f"{n_dup} baris duplikat"))

    # 9. Kombinasi track-playlist-genre-subgenre unik
    kunci = ["track_id", "playlist_id", "playlist_genre", "playlist_subgenre"]
    n_pair = int(df.duplicated(subset=kunci).sum())
    hasil.append(_hasil("Kombinasi track-playlist-genre-subgenre unik", n_pair == 0,
                        f"{n_pair} kombinasi duplikat"))

    # 10. Genre terstandardisasi
    g = df["playlist_genre"]
    rapi = (g == g.str.strip().str.lower()).all() and set(g.unique()) <= genre_valid
    hasil.append(_hasil("Genre terstandardisasi", bool(rapi),
                        f"genre: {sorted(g.unique())}"))

    # 11. release_year konsisten dengan tanggal rilis
    if "release_year" in df.columns:
        sama = (df["release_year"] == df["track_album_release_date"].dt.year) | (
            df["release_year"].isna() & df["track_album_release_date"].isna())
        hasil.append(_hasil("release_year konsisten dengan tanggal rilis",
                            bool(sama.all()), f"{int((~sama).sum())} baris tidak konsisten"))

    # 12. Hasil merge mempertahankan struktur
    if genre_analysis is not None:
        ok = (genre_analysis["playlist_genre"].is_unique
              and genre_analysis["total_tracks"].sum() == len(df)
              and genre_analysis.isnull().sum().sum() == 0)
        hasil.append(_hasil("Hasil merge: 1 baris per genre, total lagu sama", bool(ok),
                            f"{len(genre_analysis)} genre, "
                            f"total_tracks={int(genre_analysis['total_tracks'].sum())}, "
                            f"baris data={len(df)}"))

    return pd.DataFrame(hasil)


def quality_indicators(df):
    n = len(df)
    sel = n * df.shape[1]
    tgl = pd.to_datetime(df["track_album_release_date"], format="mixed", errors="coerce")
    genre = df["playlist_genre"].astype("string")
    return {
        "Jumlah baris": n,
        "Total missing values": int(df.isnull().sum().sum()),
        "Completeness (%)": round(100 * (1 - df.isnull().sum().sum() / sel), 4),
        "Exact duplicates": int(df.duplicated().sum()),
        "Tempo = 0": int((df["tempo"] == 0).sum()),
        "Loudness > 0 dB": int((df["loudness"] > 0).sum()),
        "Tanggal rilis gagal di-parse": int(tgl.isna().sum()),
        "Genre tidak terstandardisasi": int((genre != genre.str.strip().str.lower()).sum()),
        "Tipe kolom tanggal": "datetime" if pd.api.types.is_datetime64_any_dtype(
            df["track_album_release_date"]) else "string/object",
    }


def compare_quality(df_raw, df_clean):
    before, after = quality_indicators(df_raw), quality_indicators(df_clean)
    return pd.DataFrame({"Indikator": list(before),
                         "Sebelum (raw)": list(before.values()),
                         "Sesudah (cleaned)": list(after.values())})
