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
            ([18, 180, 80], [35, 255, 255])
        ],

        "Hijau": [
            ([36, 70, 60], [85, 255, 255])
        ],

        "Biru": [
            ([90, 70, 50], [130, 255, 255])
        ],

        "Ungu": [
            ([140, 100, 60], [169, 255, 255])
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



def classify_shape(contour, color=None):
    """
    Klasifikasi bentuk menggunakan:
    jumlah titik sudut, circularity,
    panjang sisi, dan sudut antar sisi.
    """

    if contour is None or len(contour) < 3:
        return "Tidak Dikenali"

    # Membuat convex hull
    hull = cv2.convexHull(contour)

    # Menghitung luas kontur asli dan convex hull
    original_area = cv2.contourArea(contour)
    hull_area = cv2.contourArea(hull)

    perimeter = cv2.arcLength(hull, True)

    # Menghitung solidity
    solidity = (
        original_area / hull_area
        if hull_area > 0 else 0
    )

    # Menghitung aspect ratio
    rect = cv2.minAreaRect(hull)
    rw, rh = rect[1]

    rotated_ratio = (
        max(rw, rh) / min(rw, rh)
        if min(rw, rh) > 0 else 0
    )

    # Filter kontur merah yang terlalu memanjang
    if color == "Merah":

        if solidity < 0.75 or rotated_ratio > 2.0:
            return None

    # Aturan tambahan untuk persegi biru
    if (
        color == "Biru"
        and original_area >= 3000
        and solidity >= 0.80
        and rotated_ratio <= 1.70
    ):
        return "Persegi"

    area = hull_area

    if area <= 0 or perimeter <= 0:
        return "Tidak Dikenali"

    # Menyederhanakan kontur
    approx = cv2.approxPolyDP(
        hull,
        0.02 * perimeter,
        True
    )

    vertices = len(approx)

    # Koreksi khusus segitiga merah yang memiliki 5 titik awal
    if (
        color == "Merah"
        and vertices == 5
        and original_area >= 3000
    ):

        approx_010 = cv2.approxPolyDP(
            hull,
            0.10 * perimeter,
            True
        )

        if len(approx_010) == 3:

            points = approx_010.reshape(
                3, 2
            ).astype(np.float32)

            edges = np.roll(
                points, -1, axis=0
            ) - points

            side_lengths = np.linalg.norm(
                edges, axis=1
            )

            angles = []

            for i in range(3):

                current = points[i]
                previous = points[(i - 1) % 3]
                next_point = points[(i + 1) % 3]

                v1 = previous - current
                v2 = next_point - current

                denominator = (
                    np.linalg.norm(v1) *
                    np.linalg.norm(v2)
                )

                if denominator <= 0:
                    angles = []
                    break

                cosine = np.dot(v1, v2) / denominator

                cosine = np.clip(
                    cosine, -1.0, 1.0
                )

                angle = np.degrees(
                    np.arccos(cosine)
                )

                angles.append(float(angle))

            if np.min(side_lengths) > 0:

                side_ratio = (
                    np.max(side_lengths) /
                    np.min(side_lengths)
                )

                valid_triangle = (
                    len(angles) == 3
                    and min(angles) >= 30
                    and max(angles) <= 110
                    and side_ratio <= 1.80
                    and solidity >= 0.80
                    and rotated_ratio <= 2.0
                )

                if valid_triangle:
                    return "Segitiga"


    # Koreksi khusus segi lima ungu
    # Memeriksa ulang kontur 6 titik dengan epsilon 0.025
    if color == "Ungu" and vertices == 6:

        approx_025 = cv2.approxPolyDP(
            hull,
            0.025 * perimeter,
            True
        )

        if len(approx_025) == 5:
            return "Segi Lima"

    # Pemeriksaan tambahan khusus segitiga merah
    # Menguji ulang kontur 4 titik menggunakan epsilon 0.03
    if color == "Merah" and vertices == 4 and original_area >= 3000:

        approx_003 = cv2.approxPolyDP(
            hull,
            0.03 * perimeter,
            True
        )

        if len(approx_003) == 3:

            points = approx_003.reshape(
                3, 2
            ).astype(np.float32)

            # Menghitung panjang ketiga sisi
            edges = np.roll(
                points, -1, axis=0
            ) - points

            side_lengths = np.linalg.norm(
                edges, axis=1
            )

            side_ratio = (
                np.max(side_lengths) /
                np.min(side_lengths)
                if np.min(side_lengths) > 0
                else float("inf")
            )

            # Menghitung ketiga sudut
            angles = []

            for i in range(3):

                current = points[i]
                previous = points[(i - 1) % 3]
                next_point = points[(i + 1) % 3]

                v1 = previous - current
                v2 = next_point - current

                denominator = (
                    np.linalg.norm(v1) *
                    np.linalg.norm(v2)
                )

                if denominator <= 0:
                    angles = []
                    break

                cosine = np.dot(v1, v2) / denominator
                cosine = np.clip(cosine, -1.0, 1.0)

                angle = np.degrees(
                    np.arccos(cosine)
                )

                angles.append(angle)

            # Validasi bentuk segitiga
            valid_triangle = (
                len(angles) == 3
                and min(angles) >= 40
                and max(angles) <= 90
                and side_ratio <= 1.5
                and solidity >= 0.80
                and rotated_ratio <= 1.5
            )

            if valid_triangle:
                return "Segitiga"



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
        # Toleransi tambahan khusus objek hijau
        if color == "Hijau":

            right_angles = all(
                65 <= angle <= 115
                for angle in angles
            )

        else:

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

            if side_ratio <= 1.10:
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

    result = image.copy()
    detections = []

    # Ambang luas khusus setiap warna
    min_area_by_color = {
        "Merah": min_area,
        "Kuning": min_area,
        "Hijau": min_area,
        "Biru": 3000,
        "Ungu": min_area
    }

    # 4. Memproses setiap warna
    for color, mask in masks.items():

        blurred = cv2.GaussianBlur(
            mask, (5, 5), 0
        )

        _, binary = cv2.threshold(
            blurred,
            127,
            255,
            cv2.THRESH_BINARY
        )

        
        # Morphological Opening
        # Kernel khusus merah menggunakan ukuran 7x7
        # Warna lainnya tetap menggunakan 5x5
        kernel_size = 7 if color == "Merah" else 5

        kernel = cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE,
            (kernel_size, kernel_size)
        )


        cleaned = cv2.morphologyEx(
            binary,
            cv2.MORPH_OPEN,
            kernel,
            iterations=1
        )

        # Mencari kontur
        contours, _ = cv2.findContours(
            cleaned,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        # Ambang luas berdasarkan warna
        color_min_area = min_area_by_color.get(
            color,
            min_area
        )

        # 5. Memproses setiap kontur
        for contour in contours:

            area = cv2.contourArea(contour)

            # Mengabaikan kontur terlalu kecil
            if area < color_min_area:
                continue

            # Mengambil bounding box
            x, y, w, h = cv2.boundingRect(contour)

            # Mengabaikan kontur yang menyentuh
            # batas gambar dengan margin 3 piksel
            margin = 3

            touches_border = (
                x <= margin or
                y <= margin or
                x + w >= image.shape[1] - margin or
                y + h >= image.shape[0] - margin
            )

            if touches_border:
                continue

            # Klasifikasi bentuk
            shape = classify_shape(contour, color)

            # Mengabaikan kontur yang ditolak oleh filter
            if shape is None:
                continue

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
