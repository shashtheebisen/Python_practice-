# dictionaries are mutable and unordered and key not repeat
# dictionaries have key:value 
# dict = {
    # "name" : "Shash",
    # "age" : 23,
    # "list" = [1,2,3,4],
    # "tuple" = (1,2,3,4)
# }
# print(dict)
# print(dict[name])

# Nested Dictionaries
# student = {
    # "name":"shash",
    # "score": {
        # "phy" : 89,
        # "che" : 98,
        # "math": 80
    # }
# }
# print(student)
# print(stundet["score"])
# print(student["score"]["phy"])

# Dictionary Methods
# myDict.keys() returns all keys
# myDict.values() returns all values
# myDict.items() returns all (key,val) pairs as tuple
# myDict.get("key"") retunrs the key accoridng to value
# mydict.update(newDict) insert the specified items to the dictionary

# student = {
#     "name":["Shash","Jiya","Siya"],
#     "age" : 24,
#     "subject": ("Maths","Science","History","Biology"),
#     "marks": 88.8,
#     "is_adult":True,
#      90.0 : 89.0
# }
# print(student)


# nested dictionaries example
# clas = {
#     "name" : "Shash",
#     "score" : {
#         "phy": 56,
#         "che":67,
#         "math":89
#     }
# }
# print(clas)

# student = {
#     "name": "rahul kumar",
#     "subjects": {
#         "phy": 97,
#         "che": 98,
#         "math": 95
#     }
# }
# print(student["subjects"]["math"])



# student = {
    # "name": "Shash",
    # "subject": "maths",
    # "score": 90
# }
# print(student.keys())
# print(list(student.keys())) #this shows the dictionary in the list 
# print(student.values())
# print(student.items())
# print(student.get("name"))
# print(len(student.get("name")))
# student.update({"city":"mumbai"})
# student.update({"score": 91})
# print(student)

