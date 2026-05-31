if 5 > 2:
  print("Five is greater than two!")
  x = 5
  y = "John"
  print(type(x))
  print(type(y))
  # This is a comment
  # written in
  # more than just one line
  print("Hello, World!")

#variables
  a, b, c = "Orange", "Banana", "Cherry"
  print(a)
  print(b)
  print(c)
  a = b = c = "Watermelon"
  print(a)
  print(b)
  print(c)
  fruits = ["apple", "banana", "cherry"]
  q, r, s = fruits
  print(q)
  print(r)
  print(s)
  t = "Python"
  u = "is"
  v = "awesome"
  print(t, u, v)
  t = "Python"
  u = "is"
  v = "awesome"
  print(t + u + v)
#Global Variables
my = "keren"

def myfunc():
  print("aku " + my)

myfunc()
#Global Variables 2
ye = "awesome"

def myfunc():
  ye = "fantastic"
  print("Python is " + ye)

myfunc()

print("Python is " + ye)
#trial
k = 'awesome'
def myfunc():
  k = 'fantastic'
myfunc()
print('I am ' + k)
#global keyword
def myfunc():
  global g
  g = "amazing"

myfunc()

print("I am " + g)
#global2
go = "tralala"

def myfunc():
  global go
  go = "capucina"

myfunc()

print("balerina " + go)