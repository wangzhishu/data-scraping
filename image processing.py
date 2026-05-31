'''
import cv2

citra = cv2.imread("D:/Folder Izzah/PENS/pemdat/foxes/alainaudet-fox-4893199_1920.jpg")

#resize ukuran foto
size = cv2.resize(citra, (0, 0), fx=0.2, fy=0.2)

cv2.imshow("Citra", size)
cv2.waitKey(0)

cv2.imwrite("D:/Folder Izzah/PENS/pemdat/foxes/alainaudet-fox-4893199_1920.jpg", citra)


import cv2
import numpy as np
import os
import glob

# 1. Tentukan lokasi folder gambar kamu
# Gunakan 'r' di depan tanda kutip agar path Windows dibaca dengan benar
folder_path = r"D:\Folder Izzah\PENS\pemdat\foxes"

# 2. Cari semua file gambar di folder tersebut
# Kode ini akan mencari file dengan ekstensi .jpg, .jpeg, dan .png
ekstensi = ['*.jpg', '*.jpeg', '*.png']
daftar_file = []
for e in ekstensi:
    daftar_file.extend(glob.glob(os.path.join(folder_path, e)))

# Ambil maksimal 10 file saja (sesuai tugas kamu)
daftar_file = daftar_file[:10]

if not daftar_file:
    print(f"Tidak ada gambar ditemukan di folder: {folder_path}")
else:
    print(f"Menemukan {len(daftar_file)} gambar. Memulai proses...\n")

# 3. Looping untuk setiap gambar
for path_file in daftar_file:
    nama_file = os.path.basename(path_file)
    print("=" * 50)
    print(f"Nama File : {nama_file}")

    # Membaca gambar dari PC
    img = cv2.imread(path_file)

    if img is None:
        print(f"Gagal membaca gambar: {nama_file}")
        continue

    # RESIZE jadi 200x200
    img_resized = cv2.resize(img, (200, 200))

    # Ukuran gambar
    H, W = img_resized.shape[:2]
    print(f"Ukuran     : {H} x {W}")

    # Tampilkan sebagian pixel RGB
    print("\nContoh Pixel RGB (5x5):")
    print(img_resized[:5, :5])

    # Buat kanvas untuk dua versi grayscale (tugas perbandingan rumus)
    grey_luminosity = np.zeros((H, W), np.uint8)
    grey_average = np.zeros((H, W), np.uint8)

    # 4. Looping Pixel Manual
    for i in range(H):
        for j in range(W):
            # OpenCV membaca format BGR
            B = img_resized[i, j, 0]
            G = img_resized[i, j, 1]
            R = img_resized[i, j, 2]

            # Rumus 1: Luminosity (0.299R + 0.587G + 0.114B)
            # Ini adalah rumus standar yang kamu minta sebelumnya
            val1 = 0.299 * R + 0.587 * G + 0.114 * B
            grey_luminosity[i, j] = np.uint8(np.clip(val1, 0, 255))

            # Rumus 2: Average (0.333R + 0.333G + 0.333B)
            val2 = 0.333 * R + 0.333 * G + 0.333 * B
            grey_average[i, j] = np.uint8(np.clip(val2, 0, 255))

    # Tampilkan sebagian pixel grayscale (dari versi luminosity)
    print("\nContoh Pixel Grayscale Luminosity (5x5):")
    print(grey_luminosity[:5, :5])

    # 5. Tampilkan Gambar di Windows (PyCharm)
    cv2.imshow(f"Original Resized - {nama_file}", img_resized)
    cv2.imshow(f"Luminosity - {nama_file}", grey_luminosity)
    cv2.imshow(f"Average - {nama_file}", grey_average)

    print("\n[INFO] Tekan sembarang tombol pada keyboard untuk lanjut ke gambar berikutnya...")

    # Menunggu input keyboard
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("=" * 50 + "\n")

print("Semua proses selesai.")
'''

import cv2
import face_recognition
import os

# 1. Path Folder
folder_path = r"D:/Folder Izzah/PENS/pemdat/mckenna grace"

# Ambil satu gambar sebagai "Pelatihan" (Referensi)
# Kita ambil gambar pertama di folder sebagai contoh
files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]

if len(files) < 2:
    print("Minimal butuh 2 gambar di folder untuk dibandingkan!")
else:
    # --- PROSES GAMBAR REFERENSI (TRAIN) ---
    img_train_path = os.path.join(folder_path, files[0])
    img_train = face_recognition.load_image_file(img_train_path)

    # RESIZE: Kecilkan agar tidak Error Memory
    img_train = cv2.resize(img_train, (0, 0), fx=0.5, fy=0.5)

    # Encoding wajah referensi
    train_encode = face_recognition.face_encodings(img_train)[0]
    print(f"Selesai meng-encode gambar referensi: {files[0]}")

    # --- PROSES GAMBAR LAINNYA (TEST) ---
    for i in range(1, len(files)):
        test_path = os.path.join(folder_path, files[i])
        img_test = face_recognition.load_image_file(test_path)

        # RESIZE lagi
        img_test = cv2.resize(img_test, (0, 0), fx=0.5, fy=0.5)

        # Cari lokasi wajah & encoding
        face_locs = face_recognition.face_locations(img_test)

        if len(face_locs) > 0:
            test_encode = face_recognition.face_encodings(img_test)[0]

            # Bandingkan!
            hasil = face_recognition.compare_faces([train_encode], test_encode)
            jarak = face_recognition.face_distance([train_encode], test_encode)

            # Gambar kotak
            top, right, bottom, left = face_locs[0]
            warna = (0, 255, 0) if hasil[0] else (0, 0, 255)  # Hijau jika sama, Merah jika beda
            cv2.rectangle(img_test, (left, top), (right, bottom), warna, 2)

            print(f"File: {files[i]} | Cocok: {hasil[0]} | Skor Jarak: {jarak[0]:.2f}")

            cv2.imshow(f"Hasil - {hasil[0]}", cv2.cvtColor(img_test, cv2.COLOR_RGB2BGR))
            cv2.waitKey(0)
        else:
            print(f"Wajah tidak ditemukan di {files[i]}")

    cv2.destroyAllWindows()


'''
import cv2
import os

# 1. Alamat file XML dan Folder
xml_path = r'C:/Users/HP/Downloads/haarcascade_frontalface_alt.xml'
path_sumber = r'D:/Folder Izzah/PENS/pemdat/artists/'

# 2. Muat Classifier
haar_face_cascade = cv2.CascadeClassifier(xml_path)

if haar_face_cascade.empty():
    print("Error: File XML tidak ditemukan!")
else:
    # 3. perulangan
    for filename in os.listdir(path_sumber):
        if filename.lower().endswith((".jpg", ".png", ".jpeg", ".webp")):

            # Baca gambar asli
            img_path = os.path.join(path_sumber, filename)
            img_asli = cv2.imread(img_path)

            if img_asli is None:
                continue

            # resize
            img_kecil = cv2.resize(img_asli, (300, 300))

            # Ubah ke Grayscale
            gray_img = cv2.cvtColor(img_kecil, cv2.COLOR_BGR2GRAY)

            # 4. Deteksi Wajah
            faces = haar_face_cascade.detectMultiScale(
                gray_img,
                scaleFactor=1.1,
                minNeighbors=5
            )

            # 5. Gambar kotak pada wajah yang terdeteksi
            for (x, y, w, h) in faces:
                cv2.rectangle(img_kecil, (x, y), (x + w, y + h), (0, 255, 0), 2)

            # 6. Tampilkan hasil
            print(f"Berhasil memproses {filename}")
            cv2.imshow("klik X untuk lanjut", img_kecil)

            # Tekan tombol apa saja di keyboard untuk lanjut ke foto berikutnya
            cv2.waitKey(0)

    cv2.destroyAllWindows()
    print("Selesai!")
    '''