"""
#IZZAH - Annisa Nailatul Izzah
#3325600071

import re
with open("C:/Users/HP/Downloads/laporan.txt", "r") as file:
    for nama in file:
        match = re.search(r"(^[A-Z],[a-z]+)\,[-],[A-Z]$", nama)
        if match:
            print(match)
        else:
            print("nama salah")


import re
with open("C:/Users/HP/Downloads/laporan.txt", "r") as file:
    data = file.read()
    for nama in data:
        match = re.

#soal 1
import re
try:
    with open("C:/Users/HP/Downloads/log.txt", "r") as file:
        log = file.readlines()

    error = []
    for baris in log:
        if re.search(r"ERROR", baris):
            error.append(baris)

    with open("C:/Users/HP/Downloads/error_log.txt", "w") as file:
        file.writelines(error)

    print("file berhasil dibuat")
except FileNotFoundError:
    print("file tidak ada")

# soal 2
import re
try:
    nama = input("Masukkan nama : ")
    email = input("Masukkan email : ")

    if not re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", email):
        raise ValueError("email tidak valid")

    else:
        print(email, "email valid")

except Exception as e:
    print("Terjadi error:", e)

#soal 3
import statistics
try:
    with open("C:/Users/HP/Downloads/nilai.txt", "r") as file:
        isi = file.readlines()

        data = []
        for angka in isi:
            angka = angka.strip() # hapus \n

            if angka.isdigit():  # if angka adlh digit
                data.append(int(angka))

        print("rata2:", statistics.mean(data))

except FileNotFoundError:
    print("File tidak ditemukan")

except Exception as e:
    print("Terjadi error:", e)

#soal 4
import re
with open("C:/Users/HP/Downloads/laporan.txt", "r") as file:
    laporan = file.read()

besar = re.findall(r"\b[A-Z][a-z]+\b", laporan)

print("jumlah kata dengan huruf depan huruf besar:", len(besar))
print("daftar katanya:", besar)
"""
#soal 5


