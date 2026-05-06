# Let's Practice with While Loop

# Que 1 - Print number from 1 to 100.
# i = 1 
# while i<=100:
#     print(i)
#     i += 1


# Que 2 - Print number from 100 to 1.
# i = 100
# while i >=1:
#     print(i)
#     i -= 1


# Que 3 - Print the multiplication table of a number n.
# suppose we consider n = 3 that's why 3 table is print you can add another value also
# i = 1
# while i <=10:
#     print(3*i)
#     i += 1


# Que 4 - Print the elements of the following list using a loop:
# [1,4,9,16,25,36,49,64,81,100]
# num = [1,4,9,16,25,36,49,64,81,100]
# index = 0 
# while index < len(num):
#     print(num[index]) #num[0] 
#     index += 1

# for example 
# traverse means ek ke baad ek perfrom krna code ko in python
# heroes = ["ranveer", "akshay", "superman", "hritik"]
# index = 0 
# while index < len(heroes):
#     print(heroes[index])
#     index += 1

# Que 5 - Search for a number x in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]
# tuple = (1,4,9,16,36,49,64,81,100)
# x = 16
# i = 0 
# while i < len(tuple):
#     if (tuple[i] == x):
#         print("found in index", i)
#     else:
#         print("finding",i)
#     i += 1


# [Reverse Numbers] Que - Write a program to print natural numbers in reverse (e.g., from n down to 1).
# i = 10
# while i >=1:
#     print(i)
#     i -= 1

# [Print Numbers] Que - Write a program to print numbers from a given starting point to an 
# end point using a while loop.
# i = 1
# while i <=10:
#     print(i)
#     i += 1

# Sum of Numbers Que - Calculate the sum of all numbers 
# in a specified range (e.g., 1 to n).
# i = 1
# while i >= 11:
#     print(i)
#     i += 1

# Que - Multiplication Table : Print the multiplication table of a given number.
# x = 5
# i = 1 #i = index
# while i <= 10:
#     print(i*x)
#     i +=1

# Que - Count Digits: Write a program to count the number of digits in an integer. 


#####Let's Practice with using for loop
# Que 1 - Print the elements of the following list using a loop:
# [1,4,9,16,25,36,49,64,81,100]
# list = [1,4,9,16,25,36,49,64,81,100]
# for num in list:
#     print(num)

# Que 2 - Search for a number x in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]
# tuple = (1,4,9,16,25,36,49,64,81,100,16)
# x = 16
# i = 0
# for num in tuple:
#     if (num == 16):
#         print("found",i)
#         break
#     i +=1


# Let's Practice using for & range()
# Que - Print numbers from 1 to 100.
# for i in range(1,101):
    # print(i)

# Que - Print numbers from 100 to 1.
# for i in range(100,0,-1):
#     print(i)

# Que - Print the multiplication table of a number n.
# n = int(input("Enter NUmber : "))
# for i in range(1,11):
#     print(i*n)