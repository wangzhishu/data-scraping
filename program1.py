"""
#1a
sapa = lambda: "Halo, selamat datang!"
print(sapa())
"""

"""
#1b
nilai = int(input("Masukkan nilai: ")) # masukkan 56
status = (lambda x: "Lulus" if x >= 56 else "Tidak Lulus")(nilai)
print(f'{nilai} berstatus {status}')
"""

"""
#1c
status = input("Masukkan status (reguler/ member/vip): ") # massukkan vip
diskon = lambda t: 0.05 if t == 'reguler' else 0.01 if t == 'member' else 0.02 if t == 'vip' else 0
print(diskon(status))
"""

"""
#2a
sapa = lambda nama ="Pengunjung": f"Halo, {nama}!"

print(sapa())
print(sapa("Alpha"))
"""

"""
#2b
hitung_total = lambda harga, pajak=0.1: harga+(harga*pajak)

print(hitung_total(100000))
print(hitung_total(100000, 0.2))
"""

"""
#3a
mahasiswa = ["Budi","Citra", "Adam", "Dina", "Eka"]
hasil = max(mahasiswa, key=lambda x: x[-1])
print(hasil)
"""

"""
#3b
mahasiswa = ["Andi", "Budi","Citra", "Diandra", "Eka"]
hasil = sorted(mahasiswa, key=lambda x: len(x))
print(hasil)
"""

"""
#4a
kata = ["python", "data", "komputasi"]
panjang = [len(k) for k in kata]
print(panjang)
"""

"""
#4b
angka = [1,2,3,4,5,6,7]
hasil = [x if x % 2 == 1 else 0 for x in angka]
print(hasil)
"""

"""
#5a
angka = [1,2]
huruf = ['a', 'b']
kombinasi = [(a, h) for a in angka for h in huruf]
print(kombinasi)
"""

"""
#5b
a = (1,2,3)
b = [4,5,6]
hasil = [[x*y for y in b] for x in a]
print(hasil)
"""

"""
#6a
def hitung_total(harga):
    pajak = lambda: harga + (harga*0.1)
    return pajak()
print(hitung_total(100000))
"""

"""
#6b
hitung = lambda h,j,d=0.1: (h*j) - ((h*j) * d)
print(hitung(40000, 2))
print(hitung(50000, 2, 0.15))
print(hitung(50000, 2))
"""

"""
#6c
def klasifikasi_suhu(suhu):
    kategori = lambda s: 'Panas' if s >= 30 else 'Sejuk' if s >= 20 else 'Dingin'
    return kategori(suhu)
print(klasifikasi_suhu(35))
print(klasifikasi_suhu(25))
print(klasifikasi_suhu(15))
"""

"""
#7a
usia = [5, 12, 17, 18, 25, 30]
klasifikasi = ['Dewasa' if u >= 18 else 'Anak-anak' for u in usia]
print(klasifikasi)
"""

"""
#7b
numbers = input("Masukkan deret angka (pisahkan dengan koma): ")
# masukkan 1,3,2,7,11
number_list = numbers.split(",")
squared_number_list = [int(number)**2 for number in number_list]

print(squared_number_list)
"""

"""
#7c
nilai = {'Andi': 85, 'Citra': 58, "Deandra" : 60, "Budi" : 72}
hasil = [nama for nama, n in nilai.items() if n > 70]
print(hasil)
"""

"""
#7d
user_input = "Saya sedang belajar python di kelas"
words = user_input.lower().split()
stopwords = ["Saya", "Kamu", "di", "sedang"]

hasil = [w for w in words if w not in stopwords]

print(hasil)
"""