# TA 12 — Prediksi Risiko Tsunami Global (XGBoost)

- **Nama:** Sigit Miraj Permana
- **NIM:** 301240037 (Kelas 5B TI, Universitas Bale Bandung)
- **Dosen:** Mohammad Bayu Anggara, S.Kom., M.Kom.
- **Sumber Dataset Kaggle:** https://www.kaggle.com/datasets/ahmeduzaki/global-earthquake-tsunami-risk-assessment-dataset

## Struktur Proyek
- `app.py` — Server Flask (root directory, siap deploy ke Vercel)
- `vercel.json` — Konfigurasi routing Vercel serverless
- `requirements.txt` — Dependensi ringan Python
- `train_model.py` — Skrip pelatihan model XGBoost
- `notebooks/TA12_XGBoost_EarthquakeTsunami.ipynb` — Notebook Jupyter lengkap
- `data/earthquake_data_tsunami.csv` — Dataset seismik (782 baris)
- `model/xgboost_tsunami_model.pkl` & `metrics.json` — Model & metrik evaluasi
- `static/images/` — 6 grafik evaluasi resolusi tinggi (tema terang)
- `templates/index.html` — Antarmuka web tema *aesthetic light* full aksen

## Menjalankan Secara Lokal
```bash
pip install -r requirements.txt
python app.py
```
Buka `http://127.0.0.1:5000` di browser.

## Deploy ke Vercel
Push folder ini ke GitHub, lalu import repository di Vercel. `vercel.json` dan `app.py` di root sudah dikonfigurasi otomatis.
