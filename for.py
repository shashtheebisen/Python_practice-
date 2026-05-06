# loops in python (for) 
# Loops are used for sequential traversal.For traversing list,string,tuples etc.
# for Loops
# for el in list:
    #some work

# list = [1,2,3]
# for el in list:
#     print(el)

# for loop with else
# for el in list: 
    #some work
# else:
    #work when loop ends

# for el in list:
    # print(el)
# else:
    # print("END")

#### Range()
# Range functions returns a sequence of numbers, starting from 0 by default, 
# and increments by 1 (by default), and stops before a specified number.
# range(start?, stop, step?)
# for example
# for el in range(5): #(end range value, yha bhi 5 print nhi hoga becuase end value print nhi hoti)
#     print(el)
# for el in range(1,5): #(1 start range hai jaha se chalu hoga or 5 end range jaha tk print hona chahiye or 5 print nhi hoga )
#     print(el)
# for el in range(1,11,2): #(1 se start and 11 me end bt 10 tk print hoga or 2 se increase hogi value)
#     print(el)


# Pass Statement
# pass is a null statement that does nothing.It is used as a placeholder for future code.
# for el in range(10):
    #   pass #(iska mtlb hai jb humko abhi code nhi likhna hai to pass likh kr code ko empty chor skte hai)


# num = [1,2,3]
# for value in num:
#     print(value)

# veg = ["potato","brital","ladyfinger", "cucumber"]
# for value in veg:
#     print(value)

# tuple = (1,2,3,4,5)
# for val in tuple:
#     print(val)

# str = "shashthee"
# for char in str:
#     print(char)

# str = "shash"
# for char in str:
#     print(char)
# else:
#     print("End")
# we are using else in specific code jb completing loop ho 


# range examples
# to print a table 
# for table in range(2,21,2):
    # print(table)

# to print a table and table ka no.user se input lo 
# table = int(input("Enter Number : "))
# for i in range(1,11):
    # print(table * i)

# to print even numbers 
# method 1 
# for i in range(1,100,2):
#     print(i)
# method 2
# for i in range(1,101):
#     if(i%2==0):
#         print(i)


# to print odd numbers 
# for i in range(1,20):
#     if(i%2!=0):
#         print(i)