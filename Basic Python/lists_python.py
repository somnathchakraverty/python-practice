#List items are ordered, changeable, and allow duplicate values.
mylist = ["apple", "banana", "cherry"]
print(mylist)
print(mylist[1])
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])

# Add items to lists
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)

#The insert() method inserts an item at the specified index:
thislist.insert(1, "Mango")
print(thislist)

#The remove() method removes the specified item.

thislist.remove("banana")
print(thislist)


#Remove the first occurrence of "banana":

thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")
print(thislist)

#The pop() method removes the specified index.

thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
del thislist[1] # will also remove the item at specific index
thislist.pop() # will remove the last item if index is not specified
print(thislist)

del thislist # will delete the list completely
# print("hello", thislist)

# forloop
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])
  
  
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)

# list comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]

print(newlist)

#sort
thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

# sort descending
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

#Join Two Lists
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)

list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

for x in list2:
  list1.append(x)

print(list1)

# join lists using extend() method
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

list1.extend(list2)
print(list1)