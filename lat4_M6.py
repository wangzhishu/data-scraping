print("Program untuk mengurutkan bilangan bulat sesuai dengan input user")
#pilih metode pengurutan
while True:
    mode = int(input("Pilih mode pengurutan (1: Ascending atau 2: Descending): "))
    if mode in [1,2]:
        break
    else:
        print("Pilihan tidak valid, coba lagi..")
#list kosong untuk menyimpan data
angka = []
while True:
    bil = int(input("Masukkan bilangan bulat: "))
    angka.append(bil)
    #algoritma bubble sort manual
    n =len(angka)
    for i in range(n-1):
        for j in range(n-1-i):
            if mode == 1: #ascending
                if angka[j] > angka[j+1]:
                    angka[j], angka[j+1] = angka[j+1], angka[j]
            elif mode == 2: #descending
                if angka[j] < angka[j+1]:
                    angka[j], angka[j+1] = angka[j+1], angka[j]
    print(angka)
    #masih mau input lagi?
    lagi = input("Masih ada bilangan yang ingin dimasukkan (adh, kgk adh) ").lower()
    if lagi != "adh":
        break