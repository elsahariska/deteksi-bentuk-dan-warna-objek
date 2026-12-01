# Sistem Deteksi dan Klasifikasi Bentuk serta Warna Objek Menggunakan OpenCV dan Streamlit

## 1. Identitas

**Nama:** Elsa Mardhatillah Hariska  
**NPM:** 2108107010048  
**Program Studi:** Informatika  
**Mata Kuliah:** Praktikum Visi Komputer

## 2. Deskripsi

Proyek ini merupakan aplikasi sederhana untuk mendeteksi dan mengklasifikasikan objek geometri berdasarkan bentuk dan warna menggunakan teknik pengolahan citra digital.

Aplikasi dibuat menggunakan bahasa pemrograman Python dengan bantuan OpenCV untuk melakukan proses pengolahan gambar dan Streamlit sebagai antarmuka aplikasi.

Sistem dapat mengenali lima kategori objek, yaitu:

| No. | Bentuk | Warna |
|---|---|---|
| 1 | Segitiga | Merah |
| 2 | Persegi Panjang | Hijau |
| 3 | Persegi | Biru |
| 4 | Lingkaran | Kuning |
| 5 | Segi Lima | Ungu |

Pengguna dapat mengunggah gambar melalui aplikasi. Sistem kemudian memproses gambar dan menampilkan perbandingan gambar asli dengan gambar hasil deteksi, serta informasi jumlah objek dan hasil klasifikasinya.

## 3. Pipeline Sistem

Proses deteksi dan klasifikasi objek dilakukan melalui beberapa tahapan sebagai berikut:

1. **Input Gambar**  
   Pengguna mengunggah gambar melalui aplikasi Streamlit.

2. **Prapemrosesan**  
   Gambar dibaca menggunakan OpenCV dan diproses menggunakan Gaussian Blur untuk membantu mengurangi noise.

3. **Konversi Ruang Warna**  
   Gambar diubah dari ruang warna BGR menjadi HSV agar proses pemisahan warna lebih mudah dilakukan.

4. **Segmentasi Warna**  
   Sistem membuat mask berdasarkan rentang warna merah, hijau, biru, kuning, dan ungu.

5. **Operasi Morfologi**  
   Morphological Opening digunakan untuk membantu mengurangi noise dan memperbaiki hasil segmentasi.

6. **Deteksi Kontur**  
   Sistem mencari kontur untuk mendapatkan batas setiap objek yang telah dipisahkan berdasarkan warna.

7. **Penyaringan Kontur**  
   Kontur diperiksa berdasarkan luas area dan posisi untuk mengurangi deteksi yang tidak diperlukan.

8. **Klasifikasi Bentuk**  
   Bentuk objek ditentukan berdasarkan karakteristik geometris, seperti jumlah titik sudut, panjang sisi, sudut antar sisi, solidity, dan rasio bentuk.

9. **Menampilkan Hasil**  
   Hasil deteksi ditampilkan melalui Streamlit berupa gambar yang telah diberi label, jumlah objek, bentuk, warna, dan luas kontur.

### Diagram Pipeline

```mermaid
flowchart TD
    A[Upload Gambar] --> B[Input dan Pembacaan Gambar]
    B --> C[Gaussian Blur]
    C --> D[Konversi BGR ke HSV]
    D --> E[Segmentasi Warna]
    E --> F[Morphological Opening]
    F --> G[Deteksi Kontur]
    G --> H[Penyaringan Kontur]
    H --> I[Klasifikasi Bentuk]
    I --> J[Menampilkan Hasil Deteksi]
    J --> K[Informasi Jumlah, Bentuk dan Warna]
```

## 4. Dataset

Dataset yang digunakan terdiri dari 20 gambar yang dikelompokkan menjadi empat kondisi pengujian.

| Kelompok Dataset | Jumlah Gambar | Jumlah Objek |
|---|---:|---:|
| Ideal | 8 | 62 |
| Cahaya | 4 | 29 |
| Sudut | 4 | 32 |
| Sulit | 4 | 32 |
| **Total** | **20** | **155** |

Penjelasan setiap kelompok:

- **Ideal:** gambar dengan kondisi pengambilan normal.
- **Cahaya:** gambar dengan variasi kondisi pencahayaan.
- **Sudut:** gambar dengan variasi sudut pengambilan.
- **Sulit:** gambar dengan kondisi yang lebih menantang, seperti objek berdekatan dan latar belakang bertekstur.

Dataset disimpan di dalam folder `dataset`, yang terdiri dari subfolder `ideal`, `cahaya`, `sudut`, dan `sulit`. File `ground_truth.csv` digunakan sebagai data acuan jumlah dan kategori objek.

## 5. Hasil Pengujian

Pengujian dilakukan menggunakan 20 gambar dari empat kelompok dataset. Hasil deteksi dibandingkan dengan Ground Truth yang telah ditentukan.

| Kelompok | Ground Truth | Hasil Deteksi | Keterangan |
|---|---:|---:|---|
| Ideal | 62 | 62 | Sesuai |
| Cahaya | 29 | 29 | Sesuai |
| Sudut | 32 | 32 | Sesuai |
| Sulit | 32 | 32 | Sesuai |
| **Total** | **155** | **155** | **Sesuai** |

Jumlah objek berdasarkan kategori:

| Kategori | Ground Truth | Hasil Deteksi |
|---|---:|---:|
| Segitiga Merah | 35 | 35 |
| Persegi Panjang Hijau | 23 | 23 |
| Persegi Biru | 35 | 35 |
| Lingkaran Kuning | 30 | 30 |
| Segi Lima Ungu | 32 | 32 |
| **Total** | **155** | **155** |

Berdasarkan hasil pengujian akhir, seluruh 20 gambar berhasil dideteksi dengan jumlah dan kategori objek yang sesuai dengan Ground Truth.

Kesesuaian jumlah objek dihitung dengan rumus:

```text
Kesesuaian = (Jumlah Hasil Deteksi / Jumlah Ground Truth) x 100%

           = (155 / 155) x 100%

           = 100%
```

Nilai tersebut menunjukkan kesesuaian jumlah objek pada dataset yang diuji, bukan pengukuran precision, recall, atau F1-score.

## 6. Eksperimen Pembanding

Selama pengerjaan proyek, dilakukan beberapa percobaan untuk memperbaiki hasil deteksi dan klasifikasi objek. Percobaan dilakukan karena pada hasil awal masih ditemukan kesalahan, terutama pada objek persegi dan persegi panjang dalam kondisi sudut serta deteksi palsu pada latar belakang bertekstur.

Beberapa eksperimen yang dilakukan:

### Eksperimen 1: Baseline

Pipeline baseline digunakan sebagai pembanding sebelum dilakukan perbaikan. Pada pengujian gambar `sudut_03.jpeg`, sistem berhasil mendeteksi 8 objek, tetapi kedua persegi biru masih salah diklasifikasikan sebagai persegi panjang.

### Eksperimen 2: Penggunaan minAreaRect()

Pada tahap ini dilakukan percobaan menggunakan `cv2.minAreaRect()` sebagai pengganti `cv2.boundingRect()` untuk memperoleh ukuran objek berdasarkan rotasi kontur.

Hasil pengujian menunjukkan bahwa metode ini memberikan perubahan pada beberapa gambar, tetapi belum konsisten memperbaiki klasifikasi persegi dan persegi panjang.

### Eksperimen 3: Pemeriksaan Geometri

Percobaan berikutnya menggunakan beberapa karakteristik geometri, seperti jumlah titik sudut, panjang sisi, kesamaan sisi yang berhadapan, sudut antar sisi, dan perbandingan panjang sisi.

Hasil percobaan masih menunjukkan beberapa kesalahan klasifikasi, sehingga dilakukan pengujian dan penyesuaian lebih lanjut.

### Eksperimen 4: Perbaikan Segmentasi dan Penyaringan

Pada tahap selanjutnya dilakukan percobaan menggunakan Morphological Opening, Edge-Border Filtering, dan penyaringan luas kontur khusus warna tertentu.

Percobaan ini membantu mengurangi beberapa deteksi palsu, terutama pada gambar dengan latar belakang bertekstur. Namun, perbaikan tersebut masih perlu dikombinasikan dengan penyesuaian klasifikasi bentuk.

### Hasil Pipeline Terbaru

Pada pipeline akhir dilakukan penyesuaian lanjutan terhadap segmentasi warna, operasi morfologi, penyaringan kontur, dan aturan klasifikasi geometris.

Hasil pengujian ulang pada 20 gambar menunjukkan bahwa sistem berhasil mendeteksi 155 objek sesuai dengan jumlah dan kategori pada Ground Truth.

File yang digunakan untuk eksperimen dan perbandingan:

- `pipeline_baseline.py`
- `pipeline_optimasi1.py`
- `pipeline_optimasi2.py`
- `pipeline.py`
- `app_baseline.py`
- `catatan_optimasi.md`

## 7. Struktur Folder

```text
deteksi-bentuk-dan-warna-objek/
│
├── app.py
├── app_baseline.py
├── pipeline.py
├── pipeline_baseline.py
├── pipeline_optimasi1.py
├── pipeline_optimasi2.py
├── catatan_optimasi.md
├── requirements.txt
├── .gitignore
├── README.md
│
└── dataset/
    ├── ground_truth.csv
    ├── ideal/
    ├── cahaya/
    ├── sudut/
    └── sulit/
```

## 8. Cara Instalasi di Laptop Lokal

### Software

- Python
- Visual Studio Code
- Git

### Langkah Instalasi

**1. Clone repository**

```bash
git clone https://github.com/elsahariska/deteksi-bentuk-dan-warna-objek.git
```

**2. Masuk ke folder proyek**

```bash
cd deteksi-bentuk-dan-warna-objek
```

**3. Buat virtual environment**

```bash
python -m venv .venv
```

**4. Aktifkan virtual environment**

Untuk Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**5. Instal pustaka yang dibutuhkan**

```bash
pip install -r requirements.txt
```

**6. Jalankan aplikasi Streamlit**

```bash
python -m streamlit run app.py
```

Aplikasi akan terbuka di browser melalui alamat lokal yang diberikan oleh Streamlit, biasanya:

```text
http://localhost:8501
```

### Menjalankan Aplikasi Baseline

Untuk mencoba pipeline sebelum optimasi:

```bash
python -m streamlit run app_baseline.py
```

---

## Penutup

Proyek ini dibuat untuk memenuhi tugas Ujian Tengah Semester mata kuliah Visi Komputer. Melalui proyek ini, dilakukan penerapan pengolahan citra menggunakan OpenCV untuk mendeteksi dan mengklasifikasikan objek berdasarkan bentuk dan warna.

Selain membuat aplikasi, proses pengerjaan juga melibatkan beberapa percobaan dan perbaikan agar hasil deteksi menjadi lebih sesuai dengan Ground Truth.
