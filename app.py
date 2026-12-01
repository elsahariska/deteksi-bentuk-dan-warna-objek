
import streamlit as st
import cv2
import numpy as np
from collections import Counter

from pipeline import detect_objects


# Konfigurasi halaman
st.set_page_config(
    page_title="Shape & Color Detector",
    page_icon="🔍",
    layout="wide"
)

# Judul aplikasi
st.title("🔍 Shape & Color Detector")

st.write(
    "Aplikasi deteksi dan klasifikasi bentuk serta warna "
    "menggunakan Computer Vision dan OpenCV."
)

st.divider()

# Upload gambar
st.subheader("Upload Gambar")

uploaded_file = st.file_uploader(
    "Pilih gambar objek geometri",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    st.caption(f"Foto yang sedang diuji: {uploaded_file.name}")

    # Membaca gambar yang diunggah
    file_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        dtype=np.uint8
    )

    original_image = cv2.imdecode(
        file_bytes,
        cv2.IMREAD_COLOR
    )

    if original_image is None:
        st.error("Gambar tidak dapat dibaca.")

    else:
        # Menjalankan deteksi OpenCV
        result_image, detections = detect_objects(
            original_image
        )

        # Konversi BGR ke RGB untuk Streamlit
        original_rgb = cv2.cvtColor(
            original_image,
            cv2.COLOR_BGR2RGB
        )

        result_rgb = cv2.cvtColor(
            result_image,
            cv2.COLOR_BGR2RGB
        )

        # Menampilkan gambar berdampingan
        st.subheader("Perbandingan Gambar")

        col1, col2 = st.columns(2)

        with col1:
            st.image(
                original_rgb,
                caption="Gambar Asli",
                use_container_width=True
            )

        with col2:
            st.image(
                result_rgb,
                caption="Hasil Deteksi",
                use_container_width=True
            )

        # Informasi hasil
        st.divider()
        st.subheader("Informasi Hasil Deteksi")

        total_objects = len(detections)

        total_shapes = len(set(
            item["Bentuk"] for item in detections
        ))

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Objek",
            total_objects
        )

        col2.metric(
            "Jenis Bentuk",
            total_shapes
        )

        # Tabel hasil
        if detections:

            st.subheader("Detail Objek")

            st.dataframe(
                detections,
                use_container_width=True
            )

            # Ringkasan bentuk
            shape_counts = Counter(
                item["Bentuk"] for item in detections
            )

            st.subheader("Jumlah Berdasarkan Bentuk")

            for shape, count in shape_counts.items():
                st.write(f"**{shape}:** {count} objek")

        else:
            st.warning(
                "Belum ada objek yang berhasil dideteksi. "
                "Coba gunakan gambar dengan warna dan bentuk "
                "yang lebih jelas."
            )

else:
    st.info("Silakan upload gambar untuk memulai deteksi.")
