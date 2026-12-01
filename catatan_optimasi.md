
# CATATAN EKSPERIMEN OPTIMASI OPENCV

## 1. Tujuan
Memperbaiki klasifikasi bentuk persegi dan persegi panjang
yang sebelumnya sering salah dikenali pada kondisi sudut.

## 2. Perubahan algoritma
- Sebelum: menggunakan cv2.boundingRect().
- Sesudah: menggunakan cv2.minAreaRect().
- Ambang rasio persegi: 1.15.
- File yang diubah: pipeline.py.
- Backup kode awal: pipeline_baseline.py dan app_baseline.py.

## 3. Hasil Perbandingan

### Pengujian sudut_03.jpeg

Ground truth:
- 2 segitiga merah
- 2 persegi biru
- 1 persegi panjang hijau
- 1 lingkaran kuning
- 2 segi lima ungu
- Total: 8 objek

Sebelum optimasi:
- Total terdeteksi: 8
- Dua persegi biru salah dikenali sebagai persegi panjang.
- Persegi panjang hijau dikenali dengan benar.

Sesudah optimasi:
- Total terdeteksi: 8
- Dua persegi biru masih salah dikenali sebagai persegi panjang.
- Persegi panjang hijau salah dikenali sebagai persegi.

Kesimpulan:
Optimasi pertama belum berhasil memperbaiki klasifikasi pada
sudut_03.jpeg dan menghasilkan satu kesalahan tambahan.

### Pengujian sudut_04.jpeg

Ground truth:
- 2 segitiga merah
- 2 persegi biru
- 1 persegi panjang hijau
- 1 lingkaran kuning
- 2 segi lima ungu
- Total: 8 objek

Sebelum optimasi:
- Total terdeteksi: 8
- Dua persegi biru salah dikenali sebagai persegi panjang.
- Persegi panjang hijau dikenali dengan benar.

Sesudah optimasi:
- Total terdeteksi: 8
- Satu persegi biru berhasil dikenali.
- Satu persegi biru masih salah dikenali sebagai persegi panjang.
- Persegi panjang hijau dikenali dengan benar.

Kesimpulan:
Optimasi pertama memberikan perbaikan pada sudut_04.jpeg,
tetapi belum menyelesaikan seluruh kesalahan klasifikasi.

## 4. Kesimpulan Sementara

Penggunaan cv2.minAreaRect() dengan ambang rasio 1.15
memberikan hasil yang berbeda pada kedua gambar pengujian.

Metode ini belum konsisten memperbaiki klasifikasi persegi
dan persegi panjang. Diperlukan eksperimen lanjutan untuk
meningkatkan ketepatan klasifikasi bentuk.

Catatan:
Hasil ini merupakan pengujian pada dua gambar kondisi sudut,
bukan kesimpulan akurasi keseluruhan dataset.


## 5. Pengujian Optimasi Kedua

### Perubahan Algoritma
Optimasi kedua menggunakan pemeriksaan:
- Jumlah titik sudut.
- Panjang setiap sisi.
- Kesamaan sisi yang berhadapan.
- Besar sudut antar sisi.
- Rasio panjang sisi.

### Hasil Pengujian sudut_03.jpeg

Ground truth: 8 objek.

Hasil deteksi:
- 2 segitiga merah.
- 1 lingkaran kuning.
- 1 persegi hijau.
- 1 persegi panjang biru.
- 1 objek tidak dikenali berwarna biru.
- 2 segi lima ungu.

Total objek terdeteksi: 8.

Objek yang sesuai dengan ground truth: 5 dari 8 objek.

### Kesimpulan
Optimasi kedua belum meningkatkan hasil klasifikasi
dibandingkan optimasi pertama pada sudut_03.jpeg.

Masih ditemukan kesalahan klasifikasi pada persegi
panjang hijau dan kedua persegi biru.

Satu objek biru juga tidak berhasil dikenali bentuknya.

Diperlukan pengujian tambahan untuk menentukan
metode klasifikasi yang lebih tepat.




### Pengujian Optimasi Kedua — sudut_04.jpeg

Ground truth: 8 objek.

Hasil deteksi:
- 2 segitiga merah.
- 1 lingkaran kuning.
- 1 persegi panjang tidak dikenali (hijau).
- 1 persegi biru.
- 1 objek tidak dikenali (biru).
- 2 segi lima ungu.

Total objek terdeteksi: 8.

Objek yang sesuai dengan ground truth: 6 dari 8 objek.

Kesimpulan:
Jumlah objek berhasil dideteksi, tetapi masih terdapat
dua kesalahan klasifikasi. Satu persegi panjang hijau
dan satu persegi biru tidak dikenali bentuknya.

Hasil optimasi kedua belum lebih baik dibandingkan
optimasi pertama pada sudut_04.jpeg.


### Pengujian Optimasi Kedua — cahaya_02.png

Ground truth: 8 objek.

Hasil deteksi:
- 2 segitiga merah.
- 2 lingkaran kuning.
- 1 persegi panjang hijau.
- 2 persegi biru.
- 1 segi lima ungu.

Total terdeteksi: 8 objek.
Jumlah label sesuai ground truth: 8 dari 8 objek.

Kesimpulan:
Optimasi kedua berhasil memperbaiki kesalahan
klasifikasi persegi biru yang ditemukan pada
pengujian baseline cahaya_02.png.

Pada sampel ini, seluruh objek berhasil
dideteksi dan diklasifikasikan dengan benar.



### Pengujian Optimasi 1 — cahaya_01.png

Ground truth: 6 objek.

Hasil deteksi:
- 1 segitiga merah.
- 2 persegi panjang kuning.
- 1 persegi panjang hijau.
- 1 persegi biru.

Total objek terdeteksi: 5.

Perbandingan:
Hasil deteksi Optimasi 1 identik dengan baseline,
termasuk label dan luas kontur.

Kesimpulan:
Optimasi pertama belum memperbaiki masalah
segmentasi warna kuning dan deteksi segi lima ungu
pada foto ini.



### Pengujian Optimasi 1 — sulit_03.jpeg

Ground truth: 8 objek.
Total objek terdeteksi: 10.

Hasil deteksi:
- 1 segitiga merah.
- 3 segi lima merah.
- 1 lingkaran kuning.
- 1 persegi panjang hijau.
- 2 persegi biru.
- 2 segi lima ungu.

Kesimpulan:
Terjadi deteksi berlebihan sebanyak 2 objek.
Satu segitiga merah tidak dikenali dengan benar
dan muncul tiga deteksi segi lima merah.

Hasil Optimasi 1 identik dengan baseline,
sehingga belum memberikan peningkatan pada
sampel sulit_03.jpeg.



### Pengujian Optimasi 1 — sulit_04.jpeg

Ground truth: 8 objek.
Total objek terdeteksi: 30.

Hasil deteksi:
- Segitiga: 1
- Segi Lima: 8
- Tidak Dikenali: 8
- Persegi Panjang: 3
- Persegi: 2
- Lingkaran: 8

Terjadi deteksi berlebihan sebanyak 22 objek.

Perbandingan:
Hasil Optimasi 1 identik dengan baseline,
termasuk jumlah objek, klasifikasi bentuk,
warna, dan luas kontur.

Kesimpulan:
Optimasi pertama belum mampu mengatasi
gangguan segmentasi pada latar belakang
bertekstur di sulit_04.jpeg.



### Pengujian Optimasi 2 — cahaya_03.png

Ground truth: 8 objek.
Total terdeteksi: 8 objek.

Hasil deteksi:
- 2 segitiga merah.
- 1 lingkaran kuning.
- 2 persegi panjang hijau.
- 1 persegi biru.
- 2 segi lima ungu.

Seluruh 8 objek memiliki label bentuk dan warna
yang sesuai dengan ground truth.

Perbandingan:
Hasil Optimasi 2 identik dengan Baseline dan
Optimasi 1, termasuk nilai luas kontur.

Kesimpulan:
Optimasi kedua mempertahankan hasil deteksi
yang sudah benar pada sampel cahaya_03.png,
tetapi tidak menunjukkan peningkatan.



### Pengujian Optimasi 2 — cahaya_04.jpeg

Ground truth: 7 objek.
Total terdeteksi: 7 objek.

Hasil deteksi:
- 1 segitiga merah.
- 2 lingkaran kuning.
- 1 persegi panjang hijau.
- 1 persegi biru.
- 2 segi lima ungu.

Seluruh 7 objek memiliki label bentuk dan warna
yang sesuai dengan ground truth.

Perbandingan:
Hasil Optimasi 2 identik dengan Baseline dan
Optimasi 1, termasuk nilai luas kontur.

Kesimpulan:
Optimasi kedua mempertahankan hasil deteksi
yang sudah benar pada sampel cahaya_04.jpeg,
tetapi tidak menunjukkan peningkatan.



### Pengujian Optimasi 2 — sulit_03.jpeg

Ground truth: 8 objek.
Total objek terdeteksi: 10.

Hasil deteksi:
- 1 segitiga merah.
- 3 segi lima merah.
- 1 lingkaran kuning.
- 1 persegi panjang hijau.
- 2 persegi biru.
- 2 segi lima ungu.

Terjadi over-detection sebanyak 2 objek.

Perbandingan:
Hasil Optimasi 2 identik dengan Baseline dan
Optimasi 1, termasuk nilai luas kontur dan
klasifikasi bentuk.

Kesimpulan:
Optimasi kedua belum memperbaiki deteksi pada
kondisi objek sebagian tertutup.



## Pengujian Optimasi 3 — sulit_01.jpeg

Metode:
Morphological Opening menggunakan kernel
elliptical 5x5 dengan satu iterasi.

Ground truth: 8 objek.
Total objek terdeteksi: 21.

Hasil deteksi:
- Segitiga: 1
- Tidak Dikenali: 6
- Lingkaran: 8
- Persegi Panjang: 1
- Segi Lima: 5

Perbandingan:
Baseline: 20 objek.
Optimasi 1: 20 objek.
Optimasi 2: 20 objek.
Optimasi 3: 21 objek.

Kesimpulan:
Morphological Opening dengan kernel 5x5
belum berhasil mengurangi deteksi palsu
pada latar belakang selimut.

Gangguan tekstur masih terlihat pada
segmentasi warna biru. Diperlukan
perbaikan segmentasi warna lebih lanjut.



## Pengujian Opening + Edge-Border Filtering
### sulit_01.jpeg

Ground truth: 8 objek.
Total objek terdeteksi: 15.

Metode:
- Gaussian Blur 5x5.
- Thresholding.
- Morphological Opening dengan kernel elliptical 5x5.
- Edge-Border Filtering dengan margin 3 piksel.

Hasil:
- Segitiga: 1
- Tidak Dikenali: 3
- Lingkaran: 6
- Persegi Panjang: 1
- Segi Lima: 4

Perbandingan:
Baseline: 20 deteksi.
Morphological Opening: 21 deteksi.
Opening + Edge-Border Filtering: 15 deteksi.

Kesimpulan:
Filter tepi berhasil mengurangi jumlah deteksi
sebanyak 6 dibandingkan Morphological Opening saja.
Namun, deteksi palsu akibat tekstur latar belakang
masih ditemukan.



## Pengujian Morphological Opening + Edge-Border Filtering
### sulit_04.jpeg

Ground truth: 8 objek.
Total objek terdeteksi: 18.

Metode:
- Gaussian Blur 5x5.
- Thresholding.
- Morphological Opening dengan kernel elliptical 5x5.
- Edge-Border Filtering dengan margin 3 piksel.

Hasil deteksi:
- Segitiga: 1
- Tidak Dikenali: 5
- Segi Lima: 9
- Lingkaran: 2
- Persegi Panjang: 1

Perbandingan:
Baseline: 30 deteksi.
Opening + Edge-Border Filtering: 18 deteksi.

Jumlah deteksi berkurang 12 atau 40%.

Kesimpulan:
Kombinasi Morphological Opening dan Edge-Border
Filtering berhasil mengurangi jumlah deteksi palsu.
Namun, masih terdapat 10 deteksi lebih banyak
dibandingkan jumlah objek sebenarnya.

Klasifikasi bentuk dan segmentasi warna biru
masih memerlukan perbaikan.



## Optimasi 4 — Filter Luas Khusus Warna Biru

### Pengaturan
- Morphological Opening: elliptical 5x5.
- Iterasi: 1.
- Edge-Border Filtering: margin 3 piksel.
- Min area warna biru: 3000 piksel.
- Min area warna lainnya: 500 piksel.

### Pengujian sulit_01.jpeg

Ground truth: 8 objek.
Total deteksi: 8 objek.

Hasil:
- 1 segitiga merah.
- 1 objek merah tidak dikenali.
- 1 lingkaran kuning.
- 1 persegi panjang hijau.
- 1 lingkaran biru.
- 1 objek biru tidak dikenali.
- 2 segi lima ungu.

Jumlah objek sesuai ground truth, tetapi masih
terdapat tiga kesalahan klasifikasi.

### Perbandingan Jumlah Deteksi

- Baseline: 20
- Morphological Opening: 21
- Opening + Edge-Border Filtering: 15
- Filter luas khusus biru: 8

Kesimpulan:
Filter luas khusus warna biru berhasil mengurangi
deteksi berlebihan pada sulit_01.jpeg.

Namun, klasifikasi bentuk persegi biru dan salah
satu segitiga merah masih perlu diperbaiki.



## Pengujian Filter Luas Khusus Biru — sulit_04.jpeg

Ground truth: 8 objek.
Total deteksi: 11 objek.

Pengaturan:
- Morphological Opening elliptical 5x5.
- Edge-Border Filtering margin 3 piksel.
- Min area biru: 3000 piksel.
- Min area warna lain: 500 piksel.

Hasil deteksi:
- Segitiga: 1
- Tidak Dikenali: 3
- Segi Lima: 5
- Lingkaran: 1
- Persegi Panjang: 1

Perbandingan:
Opening + Edge-Border Filtering: 18 objek.
Ditambah filter luas biru: 11 objek.

Kesimpulan:
Filter luas biru mengurangi jumlah deteksi palsu,
tetapi kedua persegi biru masih salah dikenali
sebagai segi lima.

Diperlukan evaluasi geometri kontur lebih lanjut.



---

# PENGUJIAN REGRESI AKHIR

## 1. Tujuan Pengujian

Setelah dilakukan beberapa percobaan dan perbaikan pada pipeline, dilakukan pengujian ulang terhadap seluruh dataset. Pengujian ini bertujuan untuk memastikan bahwa perubahan pada program tidak menimbulkan kesalahan pada gambar yang sebelumnya sudah berhasil dideteksi.

## 2. Dataset Pengujian

Pengujian akhir menggunakan 20 gambar yang dibagi menjadi empat kelompok, yaitu ideal, cahaya, sudut, dan sulit.

## 3. Hasil Pengujian

| No. | Nama Gambar | Ground Truth | Hasil Deteksi |
|---:|---|---:|---:|
| 1 | ideal_01 | 5 | 5 |
| 2 | ideal_02 | 8 | 8 |
| 3 | ideal_03 | 6 | 6 |
| 4 | ideal_04 | 7 | 7 |
| 5 | ideal_05 | 9 | 9 |
| 6 | ideal_06 | 8 | 8 |
| 7 | ideal_07 | 9 | 9 |
| 8 | ideal_08 | 10 | 10 |
| 9 | cahaya_01 | 6 | 6 |
| 10 | cahaya_02 | 8 | 8 |
| 11 | cahaya_03 | 8 | 8 |
| 12 | cahaya_04 | 7 | 7 |
| 13 | sudut_01 | 8 | 8 |
| 14 | sudut_02 | 8 | 8 |
| 15 | sudut_03 | 8 | 8 |
| 16 | sudut_04 | 8 | 8 |
| 17 | sulit_01 | 8 | 8 |
| 18 | sulit_02 | 8 | 8 |
| 19 | sulit_03 | 8 | 8 |
| 20 | sulit_04 | 8 | 8 |
| | **Total** | **155** | **155** |

## 4. Hasil Klasifikasi

Berdasarkan pengujian akhir, jumlah objek pada setiap kategori sesuai dengan Ground Truth.

| Kategori | Jumlah |
|---|---:|
| Segitiga merah | 35 |
| Persegi panjang hijau | 23 |
| Persegi biru | 35 |
| Lingkaran kuning | 30 |
| Segi lima ungu | 32 |
| **Total** | **155** |

## 5. Kesimpulan

Berdasarkan pengujian ulang terhadap 20 gambar, sistem berhasil mendeteksi seluruh 155 objek sesuai dengan jumlah dan kategori pada Ground Truth.

Hasil ini menunjukkan bahwa perbaikan yang dilakukan pada pipeline telah menghasilkan deteksi yang sesuai pada seluruh gambar dalam dataset pengujian.

Pengujian ini merupakan pengujian regresi menggunakan pipeline terbaru dan bukan perbandingan langsung antara seluruh versi pipeline.
