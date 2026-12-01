import cv2
import numpy as np
import matplotlib.pyplot as plt


def resize_image(image, max_size=1000):
    """
    Mengubah ukuran gambar agar sisi terpanjang
    tidak lebih dari 1000 piksel.
    """
    height, width = image.shape[:2]

    scale = min(max_size / max(height, width), 1)

    new_width = int(width * scale)
    new_height = int(height * scale)

    resized = cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA
    )

    return resized


def convert_to_hsv(image):
    """
    Mengubah gambar dari BGR menjadi HSV.
    """
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    return hsv

def create_color_masks(hsv_image):
    """
        Memisahkan gambar berdasarkan 5 warna:
        merah, kuning, hijau, biru, dan ungu.
        """

    color_ranges = {
        "Merah": [
            ([0, 100, 80], [10, 255, 255]),
            ([170, 100, 80], [179, 255, 255])
        ],

        "Kuning": [
            ([15, 100, 80], [35, 255, 255])
        ],

        "Hijau": [
            ([36, 70, 60], [85, 255, 255])
        ],

        "Biru": [
            ([90, 70, 50], [130, 255, 255])
        ],

        "Ungu": [
            ([131, 70, 50], [160, 255, 255])
        ]  
    }

    masks = {}

    for color, ranges in color_ranges.items():

        mask = np.zeros(
            hsv_image.shape[:2],
            dtype=np.uint8
        )

        for lower, upper in ranges:

            lower = np.array(lower, dtype=np.uint8)
            upper = np.array(upper, dtype=np.uint8)

            color_mask = cv2.inRange(
                hsv_image,
                lower,
                upper
            )

            mask = cv2.bitwise_or(mask, color_mask)

        masks[color] = mask

    return masks



def classify_shape(contour):
    """
    Klasifikasi bentuk menggunakan:
    jumlah titik sudut, circularity,
    panjang sisi, dan sudut antar sisi.
    """

    if contour is None or len(contour) < 3:
        return "Tidak Dikenali"

    # Membuat convex hull
    hull = cv2.convexHull(contour)

    area = cv2.contourArea(hull)
    perimeter = cv2.arcLength(hull, True)

    if area <= 0 or perimeter <= 0:
        return "Tidak Dikenali"

    # Menyederhanakan kontur
    approx = cv2.approxPolyDP(
        hull,
        0.02 * perimeter,
        True
    )

    vertices = len(approx)

    # Menghitung circularity
    circularity = (
        4 * np.pi * area / (perimeter ** 2)
    )

    # Segitiga
    if vertices == 3:
        return "Segitiga"

    # Segi empat
    elif vertices == 4:

        points = approx.reshape(4, 2).astype(np.float32)

        # Menghitung panjang setiap sisi
        edges = np.roll(points, -1, axis=0) - points
        side_lengths = np.linalg.norm(edges, axis=1)

        if np.min(side_lengths) <= 0:
            return "Tidak Dikenali"

        # Menghitung sudut setiap titik
        angles = []

        for i in range(4):

            current = points[i]
            previous = points[(i - 1) % 4]
            next_point = points[(i + 1) % 4]

            v1 = previous - current
            v2 = next_point - current

            cosine = np.dot(v1, v2) / (
                np.linalg.norm(v1) *
                np.linalg.norm(v2)
            )

            cosine = np.clip(cosine, -1.0, 1.0)

            angle = np.degrees(np.arccos(cosine))
            angles.append(angle)

        # Memeriksa sudut mendekati 90 derajat
        right_angles = all(
            75 <= angle <= 105
            for angle in angles
        )

        # Memeriksa kesamaan sisi berhadapan
        opposite_1 = (
            abs(side_lengths[0] - side_lengths[2]) /
            max(side_lengths[0], side_lengths[2])
        )

        opposite_2 = (
            abs(side_lengths[1] - side_lengths[3]) /
            max(side_lengths[1], side_lengths[3])
        )

        opposite_sides_equal = (
            opposite_1 <= 0.25 and
            opposite_2 <= 0.25
        )

        # Rasio panjang sisi terpanjang dan terpendek
        side_ratio = (
            np.max(side_lengths) /
            np.min(side_lengths)
        )

        # Klasifikasi persegi dan persegi panjang
        if right_angles and opposite_sides_equal:

            if side_ratio <= 1.20:
                return "Persegi"

            else:
                return "Persegi Panjang"

        return "Tidak Dikenali"

    # Segi lima
    elif vertices == 5:
        return "Segi Lima"

    # Lingkaran
    elif vertices >= 6 and circularity >= 0.80:
        return "Lingkaran"

    else:
        return "Tidak Dikenali"

def detect_objects(image, min_area=500):
    """
    Mendeteksi objek berdasarkan warna dan bentuk.
    Menghasilkan gambar dengan bounding box dan label.
    """

    # 1. Mengubah ukuran gambar
    image = resize_image(image)

    # 2. Mengubah gambar ke HSV
    hsv = convert_to_hsv(image)

    # 3. Memisahkan warna
    masks = create_color_masks(hsv)

    # Menyalin gambar untuk visualisasi
    result = image.copy()

    detections = []

    # 4. Memproses setiap warna
    for color, mask in masks.items():

        # Mengurangi noise
        blurred = cv2.GaussianBlur(mask, (5, 5), 0)

        # Thresholding
        _, binary = cv2.threshold(
            blurred,
            127,
            255,
            cv2.THRESH_BINARY
        )

        # Mencari kontur objek
        contours, _ = cv2.findContours(
            binary,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        # 5. Memproses setiap objek
        for contour in contours:

            area = cv2.contourArea(contour)

            if area < min_area:
                continue

            shape = classify_shape(contour)

            x, y, w, h = cv2.boundingRect(contour)

            # Membuat label
            label = f"{shape} - {color}"

            # Menggambar bounding box
            cv2.rectangle(
                result,
                (x, y),
                (x + w, y + h),
                (0, 0, 0),
                2
            )

            # Menampilkan label
            cv2.putText(
                result,
                label,
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 0),
                2
            )

            detections.append({
                "Bentuk": shape,
                "Warna": color,
                "Luas": round(area, 2)
            })

    return result, detections