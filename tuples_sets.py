#create a tuple
tup = (21,36,14,25)
print(tup)

#Access tuple elements
print(tup[0])
print(tup[1])
print(tup[-1])

#Tuple Length
print("Length of Tuple:", len(tup))

#Count an element
numbers = (10,20,30,20,40,20)
print("Count of 20:", numbers.count(20))
print("count of 30:", numbers.count(30))

#Find Index
print("Index of 30:", numbers.index(30))
print("Index of 40:", numbers.index(40))

#Create a Set
colors = {"Red","Blue","Green","Yellow"}
print("Set:", colors)

#Add an Element
colors.add("Black")
print("After Adding:", colors)

#Remove an element
colors.remove("Blue")
print("After Removing:", colors)

#Union of Two Sets
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print("Union:", set1.union(set2))

#Intersection of set
print("Intersection:", set1.intersection(set2))

#Difference of Sets
print("Difference:", set1.difference(set2))

#Check Membership
print("Is 3 in set1?", 3 in set1)
print("Is 10 in set1?", 10 in set1)