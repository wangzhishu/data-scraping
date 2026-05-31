x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

#random number
import random

print(random.randrange(1, 10))
#strings are array, 0;1;2;3;...
a = "Hello, World!"
print(a[1])
#for loop
for x in "banana":
  print(x)
#lenght [len], brp huruf
a = "howl's moving castle"
print(len(a))
#check string [in]
txt = "The best things in life are free!"
print("free" in txt)
txt = "The best things in life are free!"
print("expensive" in txt)
#check string [if]
txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")
#slicing, angka dibelakang : adalah sebelum angka itu
b = "Hello, World!"
print(b[2:5])
#slicing from the start
b = "Hello, World!"
print(b[:5])
#slicing to the end
b = "Hello, World!"
print(b[2:])
#negative index
b = "Hello, World!"
print(b[-5:-2])
#upper case (caps lock)
a = "Hello, World!"
print(a.upper())
#lower case (uncaps lock)
a = "Hello, World!"
print(a.lower())
#strip #returns "sandwich!" biar g ada spasi di depan or akhir
a = " sandwich! "
print(a.strip())
#replace
a = "House!"
print(a.replace("H", "J"))
#split
a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']