# Sets
# sets is the collection of the unordered items.
# each elements in the set must be unique & immutable.
# in sets we cannot add list and dict bcoz they are changeable and set are immutable
# so in set we add int,str,float,boolean,tuple
# nums = {1,2,3,4}
# set2 = {1,2,2,2} # repeated elements stored only once, so it resolved to {1,2}
# null_set = set() #empty set syntax

# Set Methods 
# set.add(el) # add an element
# set.remove(el) #removes the elem an
# set.clear() #empites the set
# set.pop() #removes a random value
# set.union(set2) #combines both set values & returns new
# set.intersection(set2) #combines common values & returns new


# set = {1,2,2,2,3,3,3,4}
# print(set)
# print(len(set))
# print(type(set))


# set = {
    #  ("name", "shash"),
    #  (67, 68)
# }


# num = set()
# print(type(num))
# num.add(1)
# num.add(2)
# num.add(2)
# num.add(3)
# num.add((1,2,3)) #tuple
# num.remove(1)
# num.clear()
# print(num)
# print(len(num))

# collection = {"we", "hello", "world", "round"}
# collection.pop()
# collection.pop()
# print(collection)
# print(collection.pop())
# print(collection.pop())

# num1 = {1,2,3,4,5}
# num2 = {1,4,6}
# print(num1)
# print(num2)
# print(num1.union(num2))
# print(num1.intersection(num2))