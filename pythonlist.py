#list
thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(thislist)
#type untuk menunjukkan tipe
mylist = ["apple", "banana", "cherry"]
print(type(mylist))
#To insert a new list item, without replacing any of the existing values
thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)
#Negative indexing means start from the end
# -1 refers to the last item, -2 refers to the second last item etc.
mylist = ['apple', 'banana', 'cherry']
print(mylist[-1])
#print but not including the specific index
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[:4]) #without the 4th index: "kiwi"
#starting from specific index
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:]) #from "cherry" to the end
# [start from (-4) : not including (-1)]
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])
#existance check
thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")
#change item value
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)
#to add an item in the end of the list
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)
#to insert a list item at a specified index
thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)
#to append elements from another list to the current list
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)
#remove
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)
#remove specific index
thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(thislist)
  #klo g dikasih indeks yg ilang yg belakang
  thislist = ["apple", "banana", "cherry"]
  thislist.pop(1)
  print(thislist)
#another way to remove with del
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)
# also del all
thislist = ["apple", "banana", "cherry"]
del thislist
#clear
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)
#loop, tulisannya berbaris
thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)
#A short hand for
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]
#loop through the list items (krg fhm)
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1
