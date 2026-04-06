# Dictionaries are used to store data values in key:value pairs.

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)

x = thisdict["model"]
print(x)

thisdict["year"] = 2018
print(thisdict)

thisdict["color"] = "red"
print(thisdict)

#remove items
thisdict.pop("model") # or del thisdict["model"]
 
print(thisdict)

#The popitem() method removes the last inserted item
thisdict.popitem()
print(thisdict)

 #The clear() method empties the dictionary:
thisdict.clear()
print(thisdict)

# loop through dictionary

for x in thisdict:
  print(thisdict[x])
  
for x in thisdict.values():
  print(x)
  
for x in thisdict.keys():
  print(x)
  
for x, y in thisdict.items():
  print(x, y)
  
# nested dictionaries
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}


# or 

child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}

print(myfamily["child2"]["name"])

for x, obj in myfamily.items():
  print(x)

  for y in obj:
    print(y + ':', obj[y])