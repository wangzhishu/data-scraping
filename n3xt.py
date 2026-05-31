#String Concatenation
a = "aku"
b = "cantik"
c = a + b
print(c)
a = "aku"
b = "cantik"
c = a + " " + b
print(c)
#f-strings
age = 36
txt = f"My name is Izzah, I am {age}"
print(txt)
#price
price = 59
txt = f"The price is {price} dollars"
print(txt)
#price with 2 decimals, 2f = 00, 3f = 000
price = 59
txt = f"The price is {price:.2f} pounds"
print(txt)
#price math operation
txt = f"The price is {20 * 59} dollars"
print(txt)
#excape character
txt = "We are the so-called \"Vikings\" from the north."
print(txt)

#\'	Single Quote
#\\	Backslash
#\n	New Line
#\r	Carriage Return
#\t	Tab
#\b	Backspace
#\f	Form Feed
#\ooo	Octal value
#\xhh	Hex value
#boolean
print(10 > 9)
print(10 == 9)
print(10 < 9)
#boolean if
a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")
#krg phm ini aph
print(bool("Hello"))
print(bool(15))
#ini jg krg phm
x = "Hello"
y = 15

print(bool(x))
print(bool(y))
#Python Arithmetic Operators
#(+): penjumlahan, (-): pengurangan, (*): perkalian, (/): pembagian
#(%): modulus, (**): pangkat, (//): pembagian, hasil mendekati
# =	[x = 5]	{x = 5}
# +=	[x += 3]	{x = x + 3}
# -=	[x -= 3]	{x = x - 3}
# *=	[x *= 3]	{x = x * 3}
# /=	[x /= 3]	{x = x / 3}
# %=	[x %= 3]	{x = x % 3}
# //=	[x //= 3]	{x = x // 3}}
# **=	[x **= 3]	{x = x ** 3}
# &=	[x &= 3]	{x = x & 3}
# |=	[x |= 3]	{x = x | 3}
# ^=	[x ^= 3]	{x = x ^ 3}
# >>=	[x >>= 3]	{x = x >> 3}
# <<=	[x <<= 3]	{x = x << 3}
# :=	[print(x := 3)]	{x = 3 print(x)}
# imana learn the operators again