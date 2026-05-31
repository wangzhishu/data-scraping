# copy a list
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)
#Another way to make a copy
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)
# also another way to make a copy
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)
#@pemrooo
# input jumlah data
n = int(input("Masukkan jumlah data: "))
data = []

# input data ke list
for i in range(n):
    item = input(f"Data ke-{i}: ")
    data.append(item)

print("Data:", data)

# ambil data berulang kali
while True:
    start = int(input("\nIndeks awal: "))
    end = int(input("Indeks akhir: "))

    # cek validitas satu2
    if start < 0 or end < 0:
        print("❌ Program hanya menerima indeks positif.")
    elif start > end:
        print("❌ Indeks awal harus lebih kecil atau sama dengan indeks akhir.")
    elif end >= len(data):
        print("❌ Indeks melebihi panjang list.")
    else:
        print("✅ Hasil:", data[start:end+1])

        # tanya lanjut atau tidak
        lagi = input("Mau ambil lagi? (y/n): ").lower()
        if lagi != "y":
            print("Program selesai.")
            break