# print ("Hello world") #this is a string and string is a collectiion of characters inside single or double quotes
# print ("hello \"shash\" how are you") # this ia escape sequences
# Escape Sequences = \' - single quote , \"  double quote , \\ backslash , 
# \n - newline , \t - tab , \b - backspace 

# name = input("Enter your name :")
# age = int(input("Enter your age :")) 
# salary = 230.23
# print("Name :", name)
# print("Age : ", age)
# print(type(salary)) 

# a = 20 
# b = 40 
# sum = a + b
# print(a ** 2)

# WAP to input 2 numbers and print their sum.
# a = int(input("Enter number 1 : "))
# b = int(input("Enter number 2 : "))
# sum = a + b 
# print("Sum of a + b :" , sum)

# 
# Write a program to input 2 floating point numbers & print thier average.
# average formula = sum / count means if 2, 1, 4 so sum hoga 2+1+4 = 7 and cpunt hoga 3 
# a = float(input("Enter number 1 :"))
# b = float(input("Enter number 2 :"))
# avg = (a+b) / 2
# print("Average :", avg)
# print("avg =", (a+b) / 2)

# WAP to input 2 int numbers, a and b . Print True if a is greater than or equal to b. If not print False.
# a = int(input("Enter number of a = "))
# b = int(input("Enter number of b = "))
# print (a>=b)
# if a >=b :
#     print("True")
# else :
#     print("False")

# name = input("Enter your first name = ")
# print ("Length of your name is = ", len(name))

# str = "Apple"
# print(str[3:])
# print(len(str))

# WAP to find the occurrence of '$' in a string.
# str = "Hi, $Iam the $ symbol $ string." 
# print(str.count("$"))

# light = "Green"

# if (light == "Red"):
#     print("stop")
# elif(light == "Green"):
#     print("go")
# elif(light == "Yellow"):
#     print("look")

# print("end of code")

# num = int(input("Enter number :"))
# if (num == 2 %0):
    # print("Number is even")
# else:
    # print("Number is odd")

# age = int(input("Enter your age = "))
# if (age>=18):
#     print("YOu are eligible for vote") # indentation for using space 
# else:
#     print("You are not eligible for vote")

# marks = int(input("Enter student marks = "))

# if (marks >= 90):
#     grade = "A"
# elif (marks >= 80 and marks < 90 ):
#     grade = "B"
# elif (marks >= 70 and marks <80):
#     grade = "C"
# else:
#     grade = "D"

# print("grade of the student is ", grade) 

# n = int(input("Enter your number : "))
# if (n%2!=0):
#     print("ODD")
# else:
#     print("EVEN") 

list = [1,2,3,4,8]
# print(type(list))
# print(len(list))
# list.append(7)
# print(list)
# list.sort()
# list.sort(reverse = True)
# list.clear()
# list.remove(2)
# list.pop(3)
# list.insert(3,45) #list.insert(index,element)
# list.append(3)
# list.count(3)
# print(list)
# list[0] = 45
# print(list)

# movie = []
# movie.append(input("Enter your movie 1"))
# movie.append(input("Enter your movie 2"))
# movie.append(input("Enter your movie 3"))
# print(movie)

# movie = []
# movie1 = input("enter your movie 1 : ")
# movie.append(movie1)
# movie2 = input("enter your movie 1 : ")
# movie.append(movie2)
# movie3 = input("enter your movie 1 : ")
# movie.append(movie3)
# print(movie)

# num = [1,2,1,1]
# # num = int(input("enter number"))
# num.copy()
# print(num)

# list = ["C", "D", "A", "A", "B", "B", "A"]
# list.sort()
# print(list)

tuple = (1,2,4,5,7,3,4)
# print(type(tuple))
# print(tuple[1:])
# print(tuple)
# print(tuple.count(2))
# print(tuple.index(4))

# tuple = (23, 45, 89, 78, 89, 89, 89)
# print(tuple.index(89))
# print(tuple.count(89))

# tuple = [1,2,4,6,1]
# if (tuple[0] == tuple[4]):
#     print("True")
# else:
#     print("False")
# print("End") 

dict = {
    "name" : " Shash",
    "class" : 8, 
    "age" : 23,
    "city" : "delhi",
    "subject" : 
             {"maths": 2, 
              "science": 3, 
              "english": 1}
}
# print(dict["subject"])
# print(type(dict))
# print((len(dict))
# print(dict.keys())
# print(dict.values())
# print(dict.items())
# dict.update({"city": "Pune"})
# dict.update({"city": "Pune"})
# dict.update({"country" : "India"})
# dict.get("name")
# print(dict)
# print(dict["subject"]["maths"])

# dict = {
#     "table": ["a piece of furniture", "list of foots and figure"],
#     "cat": "a small animal"
# }
# print(dict)
# mark = { }
# x = int(input("enter your maths marks: "))
# mark.update({"maths" : x})
# y = int(input("enter your physics marks : "))
# mark.update({"physics" : y})
# z = int(input("enter your chemistry marks : "))
# mark.update({"chemistry": z})
# print(mark)

# num = {
#     (1,2,3,4),
#     "name"
# }
# set = {1,2,4,3}
# sets = { 0,9,8,7,4}
# set.add(56)
# set.remove(1)
# set.clear()
# set.pop()
# set.pop()
# print(set.union(sets))
# print(set.intersection(sets))
# print(set)

# set = {
#     ("int", 9),
#     ("float", 9.0)
# }
# print(set)

# list = [2,3,4]
# for i in list:
#     print(i)
# else : 
#     print("end")

# list = [ 1,2,3,4]
# for i in range(1,11,2):
    # print(i)

# n = int(input("Enter your number : "))
# for i in range(1,11):
#     print(i*n)

# for i in range(1,11):
#     if (i%2!=0):
#         print("Odd", i)

# for i in range(100,0,-1):
#     print(i)

# star pattern with while loop
# i = 2
# while i < 6:
#     print("*" * 4)
#     i+=1

# i = 5 
# while i >= 1:
#     print("name")
#     i -=1
     
# i = 1 
# while i <= 5:
#     print(i)
#     if (i == 3):
#        break
#     i += 1

# i = 1 
# while i <= 10 :
#     if(i %2==0):
#         i += 1
#         continue
#     print("even")
#     i += 1

# a , b = 2, 3
# a, b = b, a
# print(a)
# print(b)

# num = int(input("Enter your number : "))
# for i in range(2, num):
#     if(num%i==0):
#         print("Not prime")
#         break 
#     else: 
#         print("Prime")
    
# num = int(input("Enter your number : "))
# if (num%2==0):
#     print("Even")
# else:
#     print("Odd")

# num = int(input("Enter your number : "))
# for i in range(1,11):
#     if(num%2==0):
#         print("Even")
#         break
# else: 
#     print("Odd")

# for i in range(1,6):
    # print("*"*6)


