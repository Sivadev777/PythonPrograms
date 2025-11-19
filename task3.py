# 1.Write a program that prints all numbers between 1 and 100 that are divisible by 3 or 5

# for i in range(1,101):
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)

# # # 2.Take a string input from the user and print the reverse using a for loop.(without [::-1])
#
# s="python is a programing language"
# rev=""
# s=str(s)
# for i in s:
#     rev=rev+i
#     print(rev)


#3.Given a number n, write a program that uses a for loop to compute the sum of its digits.
# Example: n = 1234 → Output: 10

# n=int(input("enter the number"))
# s=str(n)
# sum=0
# for i in s:
#     sum=sum+int(i)
#     print(sum)


# 4. Loop from 1 to 30 and print all numbers except those divisible by 4. Use continue.

# for i in range(1,30):
#     if i % 4 == 0:
#         continue
#     print(i)

#5 Given a string, construct a new string with all vowels removed using a loop.
# Input: "hello world" → Output: "hll wrld"
# s="hallo world"
# vowels=['a','e','i','o','u']
# for i in s:
#     if i not in vowels and i!="":
#         print(i)

#6 From a list of numbers, create a new list containing the squares of each element.
# Input: [1, 2, 3] → Output: [1, 4, 9]

# l=[1,2,3]
# for i in l:
#     print(i**2)

# 7.Given a list, sum only the elements at even indices.
# Example:
#  → Sum = 10 + 30 + 50 = 90
# l=[10, 20, 30, 40, 50]
# for i in range (0,50,10):
#     sum=sum+l[i]
#     print(sum)

# 8.Given a list of strings, print only those with length ≥ 5. Use continue to skip shorter ones.
# l=['orange','apple','banana','kiwi']
#
# for i in l:
#     if(len(i)>5):
#         print(i)

#9.print the pattern
#    **
#   ****
#  ******
#********

# k=6
# for i in range(2,9,2):
#     for p in range(1,k+1):
#         print(end=" ")
#     k=k-2
#     for j in range(1,i+1):
#             print('*',end=" ")
#     print()

# 19.print the pattern
# 1
# 4 9
# 16 25 36
#
# for i in range(1,4):
#     for j in range(1,i+1):
#         print(i**2,end=" ")
# print()