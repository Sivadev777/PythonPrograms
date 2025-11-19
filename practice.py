#wap to reverse a string without using  slice operator
# s="hello world"
# rev=""
# for i in s:
#     rev=i+rev
#     print(rev)
from operator import truediv


# # print sum of even numbers only
# n=int(input("Enter a number: "))
# sum=0
# for i in range(2,n+2):
#     if(i%2==0):
#      sum=sum+i
#      print(sum)
# # prime or not
# def prime(n):
#     if n>1:
#      for i in range(2,n):
#         if n % i == 0:
#             print("not prime")
#             break
#      else:
#             print(" prime")
#     else:
#         print("prime")
#
# prime(6)

# l=[10,20,30,40,50]
# 8.Loop from 1 to 1000 and find the first number divisible by both 7 and 11. Use break to stop once found.
# i=1
# while(i<=1000):
#     if i%7==0 and i%11==0:
#         print(i)
#         break
#     i=i+1
# # 2.Take a string input from the user and print the reverse using a for loop
# s="hello world"
# rev=""
# for i in s:
#     rev=i+rev
#     print(rev)
#
# # #3.Given a number n, write a program that uses a for loop to compute the sum of its digits.
# # # Example: n = 1234 → Output: 10
# n=1234
# s=str(n)
# sum=0
# for i in s:
#     sum=sum+int(i)
# print(sum)
#
# # 4.Print the cumulative sum of a list.
#
# n=int(input("enter the number"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
#     print(sum)

# # 5.Given two numbers a and b, calculate the sum of all numbers between them (inclusive). Use a for loop.
# # Example: a = 3, b = 7 → Output: 25
# a=3
# b=7
# sum=0
# for i in range(a,b+1):
#     sum=sum+i
# print(sum)

#
# 6.Given a list, sum only the elements at even indices.
# Example:
#  → Sum = 10 + 30 + 50 = 90
# l=[10, 20, 30, 40, 50]
# i=10
# sum=0
# for i in range(len(l)):
#     if(i%2==0):
#         sum=sum+l[i]
# print(sum)

#check armstrong
# def check_armstrong():
#     n=int(input("Enter the number"))
#     s=str(n)
#     sum=0
#     power=len(s)
#     for i in s:
#         sum=sum+int(i)**power
#         if n==sum:
#           return True
#     else:
#              return False
# s=check_armstrong()
# print(s)

# def check_prime():
#     n=int(input("Enter the number"))
#     s=str(n)
#     sum=0
#     if n>1:
#         for i in range(2,n):
#             if n%i==0:
#                 sum=sum+i
#                 print("not prime")
#                 break
#         else:
#                 print("prime")
#     else:
#             print("prime")
# check_prime()
# keys are words and values are length of the words
# s="python is a programming language"
# a={}
# d=s.split()
# for i in d:
#     a[i]=len(i)
# print(a)





