"""
#1A
data = [11,8,3,5,27,1,2]
result = list(filter(lambda x: x % 3 == 0, data))
print(result)
"""

"""
#1B
data = [11,8,3,5,27,1,2]
result = list(filter(lambda x: x // 3, data))
print(result)
"""

"""
#1C
from functools import reduce

data = [11,8,3,5,27,1,2]
result = reduce(lambda x, y: x - y, data)
print(result)
"""

"""
#2A
students = [
    {"name": "Budi", "score": 82},
    {"name": "Sinta", "score": 91},
    {"name": "Dewi", "score": 74},
    {"name": "Ali", "score": 88},
]
result = list(filter(lambda s: s["score"] >= 80, students))
print(result)
"""

"""
#2B
from functools import reduce
students = [
    {"name": "Budi", "score": 82},
    {"name": "Sinta", "score": 91},
    {"name": "Dewi", "score": 74},
    {"name": "Ali", "score": 88},
]

map_result = list(map(lambda s: s["score"], students))
reduce_result = reduce(lambda x, y: x + y, map_result)
final_result = reduce_result / len(map_result)

print(f'map_result: {map_result}')
print(f'reduce_result: {reduce_result}')
print(f'final_result: {final_result:.2f}')
"""

"""
#2C
students = [
    {"name": "Budi", "score": 82},
    {"name": "Sinta", "score": 91},
    {"name": "Dewi", "score": 74},
    {"name": "Ali", "score": 88},
]
result = list(map(
    lambda s: {**s, "status": "Lulus" if s["score"] >= 80 else 'Tidak Lulus'}, students
))

print(result)
"""

"""
#3
from functools import reduce
a = ["Alpha", "Beta", "charlie", "delta", "Echo"]
b = [1, 5, 2, 3, 10]

#
def to_lower(x):
    return x.lower()
result = list(map(to_lower, a))
print(result)

#
def get_length(x):
    return len(x) > 4
result = list(map(get_length, a))
print(result)

#
def lenght_more_than_4(x):
    return len(x) > 4
result = list(filter(lenght_more_than_4, a))
print(result)

#
def cube(x):
    return x ** 3
result = list(map(cube, b))
print(result)

#
def is_factor_of_5(x):
    return x % 5 == 0
result = list(filter(is_factor_of_5, b))
print(result)

#
result = list(map(lambda s: s.capitalize(), a))
print(result)

#
result = list(map(lambda s: s[0], a))
print(result)

#
result = list(filter(lambda s: s[0].lower() in
"aiueo", a))
print(result)

#
result = list(map(lambda x: x + 10, b))
print(result)

#
result = list(filter(lambda x: x > 50, b))
print(result)

#
result = reduce(lambda x, y: x + y, b)
print(result)

#
result = reduce(lambda x, y: x + "-" +y, a)
print(result)
"""

"""
#4.1
def hitung(n):
    if n == 0:
        return 0
    else:
        return n * (2*n + 2)

data = [3, 2, 1]

hasil = [hitung(x) for x in data]

print(hasil)
"""

"""
#4.6
def cetak_pola(n, i=1):
    # basis: jika i > n, hentikan rekursi
    if i > n:
        return

    # cetak baris ke-i
    print(buat_baris(i))

    # panggil rekursi untuk baris berikutnya
    cetak_pola(n, i + 1)


def buat_baris(i, current=1, output=""):
    # basis: jika telah mencapai panjang i karakter
    if len(output.split()) == i:
        return output

    # jika index ganjil maka cetak angka
    if len(output.split()) % 2 == 0:
        output += str(current)
    else:
        # jika genap → cetak "*"
        output += "*"
        current += 1  # angka berikutnya muncul setelah '*'

    return buat_baris(i, current, output + " ")

n = int(input("Masukkan nilai n: "))
cetak_pola(n)
"""

#4.2
def f(n):
    if n == 1:
        return 8
    return 2 * f(n - 1) + 8 * (n - 2)

data = [3, 2, 1]
hasil = [f(x) for x in data]
print(*hasil)




