# LAPORAN FINAL PROJECT TSDW

## Advanced Data Wrangling: From Raw Data to Reproducible Data Products (Spotify Dataset)

**Course:** Teknik Sampling dan Data Wrangling

**Study Program:** Bachelor of Data Science, Institut Teknologi Sepuluh Nopember (ITS)

**Project Type:** Group Project (2 Students per Group)

**Programming Language:** Python

**Group Members:**

* Anastasia Michelle Widjaja (`5052251004`)
* Daradjatun Nazat Aisyah (`5052251031`)

---

## Daftar Isi

* [A. Task A: Data Gathering and Understanding](https://www.google.com/search?q=%23a-task-a-data-gathering-and-understanding)
* [1. Latar Belakang dan Tujuan](https://www.google.com/search?q=%231-latar-belakang-dan-tujuan)
* [2. Sumber dan Karakteristik Dataset](https://www.google.com/search?q=%232-sumber-dan-karakteristik-dataset)
* [3. Tiga Pertanyaan Analisis](https://www.google.com/search?q=%233-tiga-pertanyaan-analisis)
* [4. Data Wrangling Workflow](https://www.google.com/search?q=%234-data-wrangling-workflow)


* [B. Task B: Data Quality Assessment](https://www.google.com/search?q=%23b-task-b-data-quality-assessment)
* [1. Identifikasi Permasalahan Kualitas Data](https://www.google.com/search?q=%231-identifikasi-permasalahan-kualitas-data)
* [2. Bukti dan Detail Permasalahan yang Ditemukan](https://www.google.com/search?q=%232-bukti-dan-detail-permasalahan-yang-ditemukan)
* [3. Ringkasan Data Quality Indicators](https://www.google.com/search?q=%233-ringkasan-data-quality-indicators)


* [C. Task C: Data Cleaning and Transformation](https://www.google.com/search?q=%23c-task-c-data-cleaning-and-transformation)
* [1. Metode Penanganan Missing Values dan Perbandingan Metode](https://www.google.com/search?q=%231-metode-penanganan-missing-values-dan-perbandingan-metode)
* [2. Proses Data Cleaning, Transformation, dan Integration](https://www.google.com/search?q=%232-proses-data-cleaning-transformation-dan-integration)
* [3. Alasan Pemilihan Metode Preprocessing](https://www.google.com/search?q=%233-alasan-pemilihan-metode-preprocessing)
* [4. Hasil Sensitivity Analysis](https://www.google.com/search?q=%234-hasil-sensitivity-analysis)


* [D. Task D: Data Validation and Reproducibility](https://www.google.com/search?q=%23d-task-d-data-validation-and-reproducibility)
* [1. Implementasi Automated Validation Checks](https://www.google.com/search?q=%231-implementasi-automated-validation-checks)
* [2. Hasil Validasi (PASS/FAIL)](https://www.google.com/search?q=%232-hasil-validasi-passfail)
* [3. Perbandingan Kualitas Data Sebelum dan Sesudah Preprocessing](https://www.google.com/search?q=%233-perbandingan-kualitas-data-sebelum-dan-sesudah-preprocessing)
* [4. Reproducibility dari Data Wrangling Pipeline](https://www.google.com/search?q=%234-reproducibility-dari-data-wrangling-pipeline)


* [E. Task E: Exploratory Data Analysis (EDA)](https://www.google.com/search?q=%23e-task-e-exploratory-data-analysis-eda)
* [1. Visualisasi dan Ringkasan Statistik yang Relevan](https://www.google.com/search?q=%231-visualisasi-dan-ringkasan-statistik-yang-relevan)
* [2. Jawaban Terhadap Tiga Pertanyaan Analisis](https://www.google.com/search?q=%232-jawaban-terhadap-tiga-pertanyaan-analisis)
* [3. Temuan Utama dan Interpretasi Hasil](https://www.google.com/search?q=%233-temuan-utama-dan-interpretasi-hasil)
* [4. Pengaruh Preprocessing Terhadap Hasil Analisis](https://www.google.com/search?q=%234-pengaruh-preprocessing-terhadap-hasil-analisis)


* [F. Task F: Documentation and Public Publication](https://www.google.com/search?q=%23f-task-f-documentation-and-public-publication)
* [1. Demonstrasi GitHub Repository](https://www.google.com/search?q=%231-demonstrasi-github-repository)
* [2. Demonstrasi Kaggle Notebook yang Telah Dipublikasikan](https://www.google.com/search?q=%232-demonstrasi-kaggle-notebook-yang-telah-dipublikasikan)
* [3. Kesimpulan dan Keterbatasan Project](https://www.google.com/search?q=%233-kesimpulan-dan-keterbatasan-project)
* [4. Kontribusi Masing-Masing Anggota Kelompok](https://www.google.com/search?q=%234-kontribusi-masing-masing-anggota-kelompok)



---

## A. Task A: Data Gathering and Understanding

### 1. Latar Belakang dan Tujuan

Data musik streaming berskala besar seperti Spotify sering mengandung inkonsistensi format, duplikasi, serta *missing value*. Untuk mengatasi permasalahan tersebut, dibangun sebuah *pipeline* data wrangling yang *reproducible* guna membersihkan, mengintegrasikan, serta memvalidasi dataset sebelum menjawab tiga pertanyaan analisis utama.

Proyek ini tidak hanya berfokus menjawab pertanyaan analisis, tetapi juga mendokumentasikan setiap keputusan pengolahan data beserta alasan dan dampaknya sehingga hasil analisis dapat dipertanggungjawabkan dan dijalankan ulang (*reproducible*) oleh pihak lain.

Dataset yang digunakan adalah **Spotify Songs** (`32.833` baris dan `23` kolom). Genre yang dianalisis merupakan genre playlist (`playlist_genre`), bukan genre resmi dari artis atau lagu. Analisis bersifat deskriptif dan korelasional sehingga tidak dimaksudkan untuk membuktikan hubungan sebab-akibat.

### 2. Sumber dan Karakteristik Dataset

* **Dataset:** Spotify Dataset (`spotify_songs.csv`)
* **Link Sumber:** [Final Project Dataset Repository — DS-ITS](https://github.com/neni1705/FinalProject_DataWrangling-DS-ITS/tree/488de37a5a559275194d62baa48812ce69d2307c/Dataset)
* **Dimensi Dataset:** `32.833` observasi (baris), `23` variabel (kolom), `1` file utama
* **Unit Observasi:** Kemunculan satu lagu pada satu playlist (satu lagu dapat muncul pada beberapa baris)
* **Ringkasan Entitas & Rentang Nilai:**
* `28.356` `track_id` unik
* `22.545` `track_album_id` unik
* `471` `playlist_id` unik
* `6` genre dan `24` subgenre playlist
* Rentang tanggal rilis album: `1957` hingga `29 Januari 2020`
* Rata-rata `track_popularity`: `42,5` pada skala `0–100`



Ke-23 kolom dikelompokkan menjadi empat kategori utama:

1. **Identitas lagu dan album:** `track_id`, `track_name`, `track_artist`, `track_popularity`, `track_album_id`, `track_album_name`, `track_album_release_date`
2. **Informasi playlist:** `playlist_name`, `playlist_id`, `playlist_genre`, `playlist_subgenre`
3. **Fitur audio:** `danceability`, `energy`, `key`, `loudness`, `mode`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo`
4. **Durasi lagu:** `duration_ms`

#### Data Dictionary

| No | Variable | Deskripsi | Data Type |
| --- | --- | --- | --- |
| 0 | `track_id` | ID unik lagu di Spotify | `object` |
| 1 | `track_name` | Judul lagu | `object` |
| 2 | `track_artist` | Nama artis | `object` |
| 3 | `track_popularity` | Skor popularitas lagu (0–100) | `int64` |
| 4 | `track_album_id` | ID album di Spotify | `object` |
| 5 | `track_album_name` | Nama album | `object` |
| 6 | `track_album_release_date` | Tanggal rilis album | `object` |
| 7 | `playlist_name` | Nama playlist | `object` |
| 8 | `playlist_id` | ID playlist di Spotify | `object` |
| 9 | `playlist_genre` | Genre playlist | `object` |
| 10 | `playlist_subgenre` | Subgenre playlist | `object` |
| 11 | `danceability` | Seberapa cocok lagu untuk menari (0–1) | `float64` |
| 12 | `energy` | Intensitas dan aktivitas lagu (0–1) | `float64` |
| 13 | `key` | Nada dasar lagu (0–11) | `int64` |
| 14 | `loudness` | Kekerasan suara dalam dB | `float64` |
| 15 | `mode` | Mayor = 1 atau Minor = 0 | `int64` |
| 16 | `speechiness` | Proporsi kata-kata (0–1) | `float64` |
| 17 | `acousticness` | Seberapa akustik lagu tersebut (0–1) | `float64` |
| 18 | `instrumentalness` | Kemungkinan lagu tanpa vokal (0–1) | `float64` |
| 19 | `liveness` | Kemungkinan direkam secara live (0–1) | `float64` |
| 20 | `valence` | Positivitas lagu (0–1) | `float64` |
| 21 | `tempo` | Kecepatan lagu dalam BPM | `float64` |
| 22 | `duration_ms` | Durasi lagu dalam milidetik | `int64` |

### 3. Tiga Pertanyaan Analisis

1. **Apakah lagu yang ada di lebih banyak playlist juga lebih populer?**
*(Menggunakan kolom `track_id`, `playlist_id`, dan `track_popularity`)*
2. **Bagaimana komposisi campuran genre berubah dari dekade ke dekade?**
*(Menggunakan kolom `track_album_release_date` yang dikelompokkan per dekade dan `playlist_genre`)*
3. **Siapa artis yang paling banyak muncul dan yang paling populer di tiap genre?**
*(Menggunakan kolom `track_artist`, `playlist_genre`, dan `track_popularity`)*

### 4. Data Wrangling Workflow

```text
┌─────────────────────────────────────────────┐
│ TASK A: Data Gathering & Understanding      │
│ • Load dataset Spotify                      │
│ • Analisis karakteristik & Data Dictionary  │
│ • Definisi 3 Pertanyaan Analisis (RQ)       │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ TASK B: Data Quality Assessment             │
│ • Cek missing values & duplikasi            │
│ • Cek format tipe data & outlier/range      │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ TASK C: Data Cleaning & Transformation      │
│ • Tangani missing values & tempo invalid    │
│ • Standardisasi teks & tipe data tanggal    │
│ • Integrasi tabel & Sensitivity Analysis    │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ TASK D: Validation & Reproducibility        │
│ • 12 automated validation checks (PASS/FAIL)│
│ • Perbandingan kualitas raw vs cleaned      │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ TASK E: Exploratory Data Analysis (EDA)     │
│ • Visualisasi & ringkasan statistik         │
│ • Menjawab 3 RQ & interpretasi hasil        │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ TASK F: Documentation & Publication         │
│ • Publikasi GitHub Repo & Kaggle Notebook   │
│ • Kesimpulan, keterbatasan, & kontribusi    │
└─────────────────────────────────────────────┘

```

---

## B. Task B: Data Quality Assessment

### 1. Identifikasi Permasalahan Kualitas Data

1. *Missing values* pada kolom `track_name`, `track_artist`, dan `track_album_name`.
2. Pengulangan nilai (*duplication*) pada `track_id`, `track_album_id`, dan `playlist_id`.
3. Nilai pada kolom `loudness` yang berada di atas `0 dB`.
4. Nilai pada kolom `tempo` yang berada di luar batas wajar (`0 BPM`).
5. Tipe data pada kolom `track_album_release_date` masih bertipe `object` dengan format campuran.
6. Spasi ganda serta karakter non-ASCII (emoji/aksen) pada `track_name`, `track_artist`, `track_album_name`, dan `playlist_name`.

### 2. Bukti dan Detail Permasalahan yang Ditemukan

1. **Missing Values:** Terdapat `15` nilai kosong dari `5` baris (`0,0152%` dari seluruh baris). Kelima baris kosong pada ketiga kolom metadata identitas sekaligus (`track_name`, `track_artist`, `track_album_name`), memiliki `track_popularity = 0`, dan hanya berasal dari dua `track_album_id`.

| Index | `track_id` | `track_name` | `track_artist` | `track_popularity` | `track_album_id` | `track_album_name` | `track_album_release_date` | `playlist_name` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8151 | `69gRFGOWY9OMpFJgFol1u0` | `NaN` | `NaN` | 0 | `0717UG2du6utFe7CdmpuUe3` | `NaN` | `2012-01-05` | `HIP&HOP` |
| 9282 | `5cjecvX0CmC9gK0LafSEMQ` | `NaN` | `NaN` | 0 | `03luHJEPw434tvNbme3SP8M` | `NaN` | `2017-12-01` | `GANGSTA Rap` |
| 9283 | `5TTzhRSWQS4Yu8xTgAuq6D` | `NaN` | `NaN` | 0 | `03luHJEPw434tvNbme3SP8M` | `NaN` | `2017-12-01` | `GANGSTA Rap` |
| 19568 | `3VKFip3OdAvw4OfNTgFWeQ` | `NaN` | `NaN` | 0 | `0717UG2du6utFe7CdmpuUe3` | `NaN` | `2012-01-05` | `Reggaeton viejito` |
| 19811 | `69gRFGOWY9OMpFJgFol1u0` | `NaN` | `NaN` | 0 | `0717UG2du6utFe7CdmpuUe3` | `NaN` | `2012-01-05` | `latin hip hop` |

2. **Duplikasi:** Ditemukan `4.477` baris berulang pada `track_id` (`28.356` unik), `10.288` baris berulang pada `track_album_id` (`22.545` unik), dan `32.362` baris berulang pada `playlist_id` (`471` unik). Pola ini normal karena satu lagu dapat masuk ke beberapa playlist. Pemeriksaan baris identik seluruh kolom (*exact duplicate*) maupun kombinasi `(track_id, playlist_id, playlist_genre, playlist_subgenre)` menghasilkan `0` duplikat.
3. **Nilai `loudness` di luar batas umum:** Terdapat `6` baris dengan nilai `loudness > 0 dB` (`0.302` hingga `1.275 dB`), tersebar pada genre `rap` (`3` baris), `edm` (`2` baris), dan `rock` (`1` baris). Validasi akhir menetapkan rentang `[-60, 2] dB` sehingga keenam nilai ini tetap dianggap wajar.
4. **Nilai `tempo` di luar batas range:** Ditemukan `1` baris lagu bergenre `rock` berdurasi `4.000 ms` (4 detik) dengan `tempo = 0.0`, `danceability = 0.0`, `valence = 0.0`, dan `track_popularity = 0`. Karena tempo `0 BPM` tidak mungkin terjadi pada lagu valid, baris ini dinilai sebagai data tidak valid.
5. **Tipe data `track_album_release_date`:** Terbaca sebagai `object` dengan format campuran: `30.947` baris berformat lengkap (`YYYY-MM-DD`), `1.855` baris hanya tahun (`YYYY`), dan `31` baris tahun dan bulan (`YYYY-MM`).
6. **Spasi ganda dan karakter non-ASCII:**

| No | Kolom | Spasi Awal/Akhir | Spasi Ganda (Tengah) | Karakter Non-ASCII / Emoji | Huruf Tidak Lowercase |
| --- | --- | --- | --- | --- | --- |
| 0 | `track_name` | 0 | 0 | 1.501 | N/A (Free Text) |
| 1 | `track_artist` | 0 | 0 | 961 | N/A (Free Text) |
| 2 | `track_album_name` | 0 | 0 | 1.307 | N/A (Free Text) |
| 3 | `playlist_name` | 0 | 1.257 | 4.783 | N/A (Free Text) |

### 3. Ringkasan Data Quality Indicators

| No | Indikator | Nilai (%) | Jumlah | Total Diperiksa | Interpretasi |
| --- | --- | --- | --- | --- | --- |
| 0 | Completeness Rate | `99.9980%` | 755.144 | 755.159 | 755.144 dari 755.159 sel data terisi |
| 1 | Missing Value Rate | `0.0020%` | 15 | 755.159 | Ditemukan 15 nilai kosong dari total 755.159 sel |
| 2 | Exact Duplicate Rate | `0.0000%` | 0 | 32.833 | Ditemukan 0 baris duplikat dari total 32.833 baris |
| 3 | Validity Rate | `99.9984%` | 426.822 | 426.829 | 426.822 nilai valid dan 7 nilai tidak valid (6 loudness + 1 tempo) |
| 4 | Consistency Rate | `100.0000%` | 32.833 | 32.833 | 0 genre memiliki format tidak konsisten |

---

## C. Task C: Data Cleaning and Transformation

### 1. Metode Penanganan Missing Values dan Perbandingan Metode

* **Deletion (Dipilih):** Menghapus baris yang memiliki *missing values* pada kolom metadata identitas (`track_name`, `track_artist`, `track_album_name`). Karena proporsinya sangat kecil (`0,0152%`), penghapusan tidak menimbulkan bias signifikan terhadap analisis dan mencegah penambahan metadata palsu.
* **Imputasi `"Unknown"`:** Mengganti *missing values* dengan string `"Unknown"` untuk mempertahankan jumlah baris sekaligus menandai ketiadaan metadata.
* **Imputasi Mode:** Mengganti *missing values* dengan nilai modus tiap kolom, namun berpotensi meningkatkan dominasi kategori tertentu secara artifisial.

### 2. Proses Data Cleaning, Transformation, dan Integration

Seluruh langkah pembersihan dan transformasi diimplementasikan secara modular pada folder `src/`:

#### `src/cleaning.py`

```python
import pandas as pd

kolom_identitas = ["track_name", "track_artist", "track_album_name"]

def preprocessing(df):
    df_clean = df.copy()

    # 1. Missing values
    df_clean = df_clean.dropna(subset=kolom_identitas)

    # 2. Tempo tidak valid (tempo == 0)
    df_clean = df_clean[df_clean["tempo"] != 0]

    # 3. Standardisasi genre & subgenre
    for kol in ["playlist_genre", "playlist_subgenre"]:
        df_clean[kol] = df_clean[kol].str.strip().str.lower()

    # 4. Konversi tanggal rilis ke datetime
    df_clean["track_album_release_date"] = pd.to_datetime(
        df_clean["track_album_release_date"], format="mixed", errors="coerce"
    )

    return df_clean.reset_index(drop=True)

```

#### `src/transformation.py`

```python
import pandas as pd

def add_release_year(df):
    df = df.copy()
    df["release_year"] = df["track_album_release_date"].dt.year
    return df

```

Hasil pembersihan menghasilkan `32.827` baris bersih. Pada tahap transformasi dan integrasi (`src/transformation.py`), fungsi `add_release_year()` menurunkan kolom `release_year` untuk pengelompokan dekade, sementara `build_genre_tables()` menyusun dan menggabungkan (*merge*) tabel agregasi per genre yang menghasilkan `6` baris (1 baris per genre) dengan total lagu tervalidasi sama dengan data bersih (`32.827`).

### 3. Alasan Pemilihan Metode Preprocessing

1. **Menghapus 5 baris *missing values*:** Atribut identitas lagu bersifat unik sehingga tidak dapat ditebak secara statistik, dan porsi data yang dihapus hanya `0,0152%`.
2. **Menghapus 1 baris `tempo == 0`:** Tidak ada lagu valid yang memiliki tempo `0 BPM`.
3. **Menstandarkan `playlist_genre` dan `playlist_subgenre`:** Menggunakan `.str.strip().str.lower()` agar penulisan kategori seragam.
4. **Mengubah tipe `track_album_release_date` menjadi `datetime`:** Menggunakan `format="mixed"` agar format campuran tanggal dapat diurai untuk ekstraksi tahun dan dekade.
5. **Mempertahankan duplikasi ID (`track_id`, `track_album_id`, `playlist_id`):** Mencerminkan relasi struktural (satu lagu dapat muncul pada banyak playlist) dan bukan merupakan *exact duplicate*.
6. **Mempertahankan 6 baris `loudness > 0 dB`:** Masih dalam rentang toleransi `[-60, 2] dB` dan terjadi pada genre ber-kompresi audio tinggi.
7. **Mempertahankan spasi ganda dan karakter non-ASCII pada nama lagu/artis/playlist:** Merupakan bagian dari identitas resmi dan ekspresi artistik asli, serta tidak dipakai sebagai kunci *grouping*.

### 4. Hasil Sensitivity Analysis

Perbandingan rata-rata kolom numerik antara metode **Deletion**, **Unknown**, dan **Mode**:

| No | Variabel | Deletion | Unknown | Mode | Selisih (Deletion - Mode) |
| --- | --- | --- | --- | --- | --- |
| 0 | `danceability` | 0.654850 | 0.654850 | 0.654850 | `8.604728e-07` |
| 1 | `energy` | 0.698603 | 0.698619 | 0.698619 | `-1.665967e-05` |
| 2 | `loudness` | -6.719499 | -6.719529 | -6.719499 | `-2.989813e-05` |
| 3 | `speechiness` | 0.107068 | 0.107053 | 0.107068 | `-1.459911e-05` |
| 4 | `acousticness` | 0.175352 | 0.175334 | 0.175334 | `1.780092e-05` |
| 5 | `instrumentalness` | 0.084760 | 0.084747 | 0.084747 | `1.270884e-05` |
| 6 | `valence` | 0.510556 | 0.510561 | 0.510561 | `-5.093065e-06` |
| 7 | `tempo` | 120.883642 | 120.881132 | 120.881132 | `2.510012e-03` |

Selisih antar ketiga metode sangat kecil sehingga pilihan metode tidak mengubah ringkasan statistik. **Deletion** dipilih karena paling sederhana dan tidak menyisipkan nilai buatan pada metadata identitas lagu.

---

## D. Task D: Data Validation and Reproducibility

### 1. Implementasi Automated Validation Checks

Fungsi `run_validation(df_clean, genre_analysis)` pada `src/validation.py` menjalankan **12 pemeriksaan otomatis** yang dikelompokkan menjadi:

1. Struktur kolom dan tipe data.
2. Kelengkapan metadata identitas (*zero missing values*).
3. Validitas rentang nilai numerik (fitur audio `[0, 1]`, `popularity` `0–100`, `key` `0–11`, `mode` `0/1`, `tempo > 0`, `duration_ms > 0`, `loudness` `[-60, 2]` dB).
4. Keunikan baris (*exact duplicate*) serta keunikan kombinasi `track-playlist-genre-subgenre`.
5. Standardisasi genre, konsistensi `release_year` terhadap tanggal rilis, dan integritas hasil *merge*.

### 2. Hasil Validasi (`reports/validation_results.csv`)

* **Total check:** `12`
* **PASS:** `12`
* **FAIL:** `0`

| No | Check | Status | Detail |
| --- | --- | --- | --- |
| 0 | Kolom wajib ada | **PASS** | Semua 23 kolom ada |
| 1 | Tipe data benar | **PASS** | Kolom non-numerik: `[]`; tanggal datetime: `True` |
| 2 | Tidak ada missing pada metadata identitas | **PASS** | `0` nilai kosong |
| 3 | Fitur audio dalam rentang `[0, 1]` | **PASS** | `0` nilai di luar rentang |
| 4 | `popularity` `0–100`, `key` `0–11`, `mode` `0/1` | **PASS** | `0` nilai tidak valid |
| 5 | `tempo > 0` dan `duration_ms > 0` | **PASS** | `0` nilai tidak valid |
| 6 | `loudness` dalam `[-60, 2]` dB | **PASS** | `0` nilai di luar rentang |
| 7 | Tidak ada exact duplicate | **PASS** | `0` baris duplikat |
| 8 | Kombinasi `track-playlist-genre-subgenre` unik | **PASS** | `0` kombinasi duplikat |
| 9 | Genre terstandardisasi | **PASS** | `genre: ['edm', 'latin', 'pop', 'r&b', 'rap', 'rock']` |
| 10 | `release_year` konsisten dengan tanggal rilis | **PASS** | `0` baris tidak konsisten |
| 11 | Hasil merge: 1 baris per genre, total lagu sama | **PASS** | `6` genre, `total_tracks = 32827`, baris data `n = 32827` |

### 3. Perbandingan Kualitas Data Sebelum dan Sesudah Preprocessing

Hasil perbandingan disimpan pada `reports/quality_comparison.csv`:

| No | Indikator | Sebelum (`raw`) | Sesudah (`cleaned`) |
| --- | --- | --- | --- |
| 0 | Jumlah baris | `32.833` | `32.827` |
| 1 | Total missing values | `15` | `0` |
| 2 | Completeness (%) | `99.998%` | `100.0%` |
| 3 | Exact duplicates | `0` | `0` |
| 4 | `Tempo == 0` | `1` | `0` |
| 5 | `Loudness > 0 dB` | `6` | `6` |
| 6 | Tanggal rilis gagal di-parse | `0` | `0` |
| 7 | Genre tidak terstandardisasi | `0` | `0` |
| 8 | Tipe kolom tanggal | `string/object` | `datetime` |

### 4. Reproducibility dari Data Wrangling Pipeline

Pipeline dijalankan dari dataset mentah (`data/raw/spotify_songs.csv`) menggunakan *relative paths* dan modul terpisah pada folder `src/`. Uji eksekusi ulang (*reproducibility verification*) menunjukkan output yang identik:

```python
df_ulang = add_release_year(preprocessing(pd.read_csv("data/raw/spotify_songs.csv")))
df_ulang.to_csv("data/processed/_cek_ulang.csv", index=False)
sama = pd.read_csv("data/processed/spotify_songs_cleaned.csv").equals(
    pd.read_csv("data/processed/_cek_ulang.csv")
)
os.remove("data/processed/_cek_ulang.csv")
print("Run ulang identik:", "PASS" if sama else "FAIL")
# Output: Run ulang identik: PASS

```

---

## E. Task E: Exploratory Data Analysis (EDA)

### 1. Visualisasi dan Ringkasan Statistik yang Relevan

* **Pertanyaan 1:** Menggunakan *boxplot* dan korelasi peringkat **Spearman** (non-parametrik) pada `28.351` lagu unik dengan pengelompokan jumlah playlist menjadi `1`, `2`, `3`, dan `4+`.
* **Pertanyaan 2:** Menggunakan *stacked bar chart* untuk menggambarkan proporsi persentase genre pada setiap dekade.
* **Pertanyaan 3:** Menggunakan *horizontal bar chart* peringkat 5 artis teratas pada tiap genre berdasarkan (1) jumlah lagu unik dan (2) rata-rata popularitas (dengan syarat minimal `5` lagu).

### 2. Jawaban Terhadap Tiga Pertanyaan Analisis

#### 1) Apakah lagu yang ada di lebih banyak playlist juga lebih populer?

**Ya**, lagu yang muncul di lebih banyak playlist cenderung lebih populer, tetapi hubungannya lemah (**korelasi Spearman $\rho = 0,295$; $p < 0,001$**). Rata-rata popularitas naik dari `37,1` (1 playlist) menjadi `55,6` (2 playlist), `68,0` (3 playlist), dan `78,6` (4+ playlist). Sebanyak `90,1%` lagu unik hanya muncul di satu playlist, sedangkan hanya `0,8%` yang muncul di empat playlist atau lebih.

| Kelompok | Jumlah Lagu | Rata-rata | Median | Std Dev | Persen Lagu (%) | Persen Popularitas 0 (%) |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | 25.534 | 37.1 | 40.0 | 22.8 | 90.1 | 10.1 |
| `2` | 2.112 | 55.6 | 62.0 | 22.2 | 7.4 | 1.4 |
| `3` | 481 | 68.0 | 73.0 | 17.8 | 1.7 | 0.0 |
| `4+` | 224 | 78.6 | 82.0 | 16.0 | 0.8 | 0.0 |

#### 2) Bagaimana komposisi campuran genre berubah dari dekade ke dekade?

Komposisi genre bergeser dari dominasi **Rock** menjadi lebih beragam: Rock mendominasi pada `≤1970-an` (`86,7%`) dan `1980-an` (`62,4%`), R&B (`34,0%`) serta Rap (`27,6%`) memimpin pada `1990-an`, komposisi makin seimbang pada `2000-an`, lalu pada `2010-an` **EDM** menjadi teratas (`24,2%`) sementara Rock menyusut menjadi `6,3%`. *(Data tahun 2020 hanya mencakup bulan Januari dengan 723 lagu sehingga tidak dibandingkan sebagai satu dekade penuh).*

| Dekade | Jumlah Lagu | EDM (%) | Latin (%) | Pop (%) | R&B (%) | Rap (%) | Rock (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `≤1970-an` | 944 | 0.4 | 0.4 | 2.0 | 9.1 | 1.4 | **86.7** |
| `1980-an` | 1.156 | 0.4 | 4.8 | 10.0 | 17.8 | 4.5 | **62.4** |
| `1990-an` | 2.135 | 0.5 | 7.2 | 5.7 | **34.0** | 27.6 | 25.1 |
| `2000-an` | 3.900 | 4.1 | 16.7 | 11.3 | 24.1 | 19.1 | **24.7** |
| `2010-an` | 21.521 | **24.2** | 17.0 | 19.8 | 14.4 | 18.3 | 6.3 |
| `2020 (Jan saja)` | 723 | 21.9 | 15.5 | 22.8 | 12.3 | 21.3 | 6.2 |

#### 3) Siapa artis yang paling banyak muncul dan yang paling populer di tiap genre?

Artis yang paling banyak muncul **berbeda** dengan artis yang paling populer (minimal 5 lagu) pada seluruh genre, menunjukkan bahwa kuantitas lagu dalam playlist tidak sama dengan tingginya popularitas.

| Genre | Kriteria Peringkat | Peringkat | Artis | Jumlah Lagu | Rata-rata Popularitas |
| --- | --- | --- | --- | --- | --- |
| **EDM** | Paling banyak muncul | 1 | Martin Garrix | 79 | 39.6 |
| **EDM** | Paling populer (min. 5 lagu) | 1 | Camila Cabello | 5 | 81.6 |
| **Latin** | Paling banyak muncul | 1 | Don Omar | 83 | 39.5 |
| **Latin** | Paling populer (min. 5 lagu) | 1 | Dimelo Flow | 5 | 76.8 |
| **Pop** | Paling banyak muncul | 1 | Javiera Mena | 43 | — |
| **Pop** | Paling populer (min. 5 lagu) | 1 | Billie Eilish | — | — |
| **R&B** | Paling banyak muncul | 1 | Bobby Brown | 41 | — |
| **R&B** | Paling populer (min. 5 lagu) | 1 | Harry Styles | — | — |
| **Rap** | Paling banyak muncul | 1 | Logic | 65 | — |
| **Rap** | Paling populer (min. 5 lagu) | 1 | DaBaby | — | — |
| **Rock** | Paling banyak muncul | 1 | Queen | 128 | 42.5 |
| **Rock** | Paling populer (min. 5 lagu) | 1 | Green Day | 6 | 73.5 |

### 3. Temuan Utama dan Interpretasi Hasil

1. **Playlist dan Popularitas:** Lagu di 4+ playlist memiliki rata-rata popularitas `78,6`, jauh di atas lagu di 1 playlist (`37,1`). Namun korelasinya lemah ($\rho = 0,295$), sehingga jumlah playlist bukan penentu tunggal maupun bukti kausalitas popularitas.
2. **Pergeseran Genre:** Proporsi lagu Rock turun dari `86,7%` (`≤1970-an`) menjadi `6,3%` (`2010-an`), sedangkan EDM menjadi teratas (`24,2%`). Komposisi genre dalam dataset menjadi jauh lebih beragam pada rilisan dekade terbaru.
3. **Artis Teratas:** Di tiap genre, artis paling produktif berbeda dari artis dengan skor popularitas rata-rata tertinggi.

### 4. Pengaruh Preprocessing Terhadap Hasil Analisis

1. **Penghapusan 6 baris (`32.833` $\rightarrow$ `32.827`):** Hanya memangkas sekitar `0,02%` data sehingga temuan utama dan ringkasan statistik tidak berubah.
2. **Konversi `track_album_release_date` ke `datetime`:** Memungkinkan ekstraksi tahun rilis (`release_year`) dan pengelompokan dekade untuk menjawab Pertanyaan 2.
3. **Standardisasi `playlist_genre` dan `playlist_subgenre`:** Menghilangkan spasi berlebih dan menyeragamkan huruf kecil sehingga pengelompokan genre berjalan konsisten.

---

## F. Task F: Documentation and Public Publication

### 1. Demonstrasi GitHub Repository

* **Repository Name:** `final-project-data-wrangling` (Public)

```text
final-project-data-wrangling/
├── data/
│   ├── raw/                  # Dataset asli (spotify_songs.csv)
│   ├── interim/              # Hasil tahap antara
│   └── processed/            # Dataset bersih (spotify_songs_cleaned.csv)
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_quality_assessment.ipynb
│   ├── 03_cleaning_transformation.ipynb
│   ├── 04_validation_eda.ipynb
│   └── 05_kaggle_publication.ipynb
├── src/
│   ├── cleaning.py           # Modul pembersihan data
│   ├── transformation.py     # Modul transformasi & integrasi tabel
│   └── validation.py         # Modul automated validation & perbandingan kualitas
├── reports/
│   ├── data_dictionary.csv
│   ├── quality_issue_log.csv
│   ├── quality_comparison.csv
│   └── validation_results.csv
├── figures/                  # Grafik hasil analisis
├── requirements.txt          # Daftar dependensi Python
├── README.md                 # Dokumentasi lengkap & panduan reproduksibilitas
└── .gitignore

```

### 2. Demonstrasi Kaggle Notebook yang Telah Dipublikasikan

Seluruh rangkaian notebook telah dipublikasikan secara publik di Kaggle:

1. `01-data-understanding`
2. `02-quality-assessment`
3. `03-cleaning-transformation`
4. `04-validation-eda`
5. `05-kaggle-publication`

### 3. Kesimpulan dan Keterbatasan Project

#### Kesimpulan

1. Lagu yang terdapat di lebih banyak playlist cenderung lebih populer (`78,6` pada 4+ playlist vs `37,1` pada 1 playlist), meskipun korelasinya lemah ($\rho = 0,295$).
2. Komposisi genre bergeser dari dominasi Rock (`86,7%` pada `≤1970-an`) menjadi lebih beragam dengan EDM memimpin pada dekade `2010-an` (`24,2%`).
3. Artis yang paling sering muncul di setiap genre berbeda dari artis yang paling populer.
4. Pembersihan data (penghapusan 6 baris bermasalah, konversi tipe tanggal, dan standardisasi teks genre) meningkatkan *completeness* menjadi `100%` dan meloloskan `12/12` uji validasi tanpa mengubah hasil analisis utama.

#### Keterbatasan

1. Dataset hanya berisi lagu dari sampel playlist tertentu di Spotify sehingga tidak merepresentasikan keseluruhan industri musik.
2. Sebaran tahun rilis tidak seimbang (didominasi dekade 2010-an, sementara data tahun 2020 hanya mencakup bulan Januari).
3. Sekitar `9%` lagu unik (`2.615` lagu) memiliki skor popularitas `0` yang penyebabnya tidak dapat dijelaskan dari variabel yang tersedia.
4. Sekitar `90,1%` lagu hanya muncul di 1 playlist sehingga ukuran kelompok perbandingan antar jumlah playlist sangat tidak seimbang.
5. Peringkat artis terpopuler bergantung pada penentuan batas minimal jumlah lagu (`min. 5 lagu`).

### 4. Kontribusi Masing-Masing Anggota Kelompok

* **Anastasia Michelle Widjaja (`5052251004`):** Diskusi perancangan Task A–E, *coding* Task A (bersama), Task B (*Data Quality Assessment*), Task D (*Data Validation & Reproducibility*), serta penyusunan slide presentasi dan laporan akhir bersama.
* **Daradjatun Nazat Aisyah (`5052251031`):** Diskusi perancangan Task A–E, *coding* Task A (bersama), Task C (*Data Cleaning & Transformation*), Task E (*Exploratory Data Analysis*), serta penyusunan slide presentasi dan laporan akhir bersama.

---
