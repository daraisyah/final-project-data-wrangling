# Final Project Data Wrangling: Spotify Songs

Proyek data wrangling pada dataset Spotify Songs (±32 ribu lagu, 23 kolom): pemahaman data, penilaian kualitas, lalu pembersihan dan transformasi.

## Struktur Repo
```
data/raw/         dataset asli (spotify_songs.csv)
data/interim/     (kosong) tempat hasil tahap antara saat notebook dijalankan
data/processed/   (kosong) tempat data bersih hasil akhir saat notebook dijalankan
notebooks /        notebook analisis (jalankan berurutan 01 → 03)
figures/          grafik hasil analisis (dibuat saat notebook dijalankan)
reports/          data_dictionary.csv, quality_issue_log.csv, spotify_songs_cleaned.csv
src/              modul Python: cleaning.py, transformation.py, validation.py
```

## Cara Menjalankan

### Opsi 1: Google Colab (tanpa instalasi)
Klik badge, lalu **Runtime → Run all**. Jalankan berurutan.

| Notebook | Link |
|---|---|
| 01 Data Understanding | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/daraisyah/final-project-data-wrangling/blob/main/notebooks/01-data-understanding.ipynb) |
| 02 Quality Assessment | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/daraisyah/final-project-data-wrangling/blob/main/notebooks/02-quality-assessment.ipynb) |
| 03 Cleaning & Transformation | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/daraisyah/final-project-data-wrangling/blob/main/notebooks/03_cleaning_transformation.ipynb) |
| 04 Validation EDA | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/daraisyah/final-project-data-wrangling/blob/main/notebooks/04-validation-eda.ipynb) |
| 05 Kaggle Publication | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/daraisyah/final-project-data-wrangling/blob/main/notebooks/05-kaggle-publication.ipynb) |
### Opsi 2: Lokal
```bash
git clone https://github.com/daraisyah/final-project-data-wrangling.git
cd final-project-data-wrangling
pip install -r requirements.txt jupyter
jupyter notebook
```
Jalankan Jupyter dari root repo, lalu buka notebook di folder `notebooks/`.

## Dataset
Spotify Songs, sumber: Kaggle (daradjatun/spotify-datasets). Cek lisensi di halaman dataset aslinya.
