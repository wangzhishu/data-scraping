


print("i love you\n\n")
print("pls love me back")
print(str(160))
print("hi, i'm " + str(160) + " cm")
print (1//2+4)
print((7 % 8)) #jika angka dpn lbh kcl dr angka blkg maka hasil = angka dpn
counter = 5
while counter > 0:
    print ("nilai:", counter)
    counter -=1
print("nilai luar: ", counter)
###
bil_trbsr = -9999
bil = int(input("masukkan bilbul atau -1 untuk stop: "))
while bil != -1:
    if bil > bil_trbsr:
        bil_trbsr = bil
    bil = int(input("masukkan bilbul atau -1 untuk stop: "))
print("bil trbsr adlh: ", bil_trbsr)