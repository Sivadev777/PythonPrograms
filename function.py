#fuction definition
# def add():
#     "addition of two numbers"
#     n1=int(input("enter first number"))
#     n2=int(input("enter second number"))
#     sum=n1+n2
#     print(sum)
#     return
# #function call
# add()

#define a function to find factorial of a number
# def fact():
#     n=int(input("enter the number"))
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     print(fact)
#
#     return
# fact()

#define a fuction to find reverse of a number
# def rev():
#     n=int(input("enter the number"))
#     s=str(n)
#     rev=""
#     for i in s:
#         rev=i+rev
#     print(rev)
#     return
# rev()

#define a function to check whether a number is prime or not
# def prime():
#     n=int(input("enter the number"))
#     if n>1:
#         for i in range(2,n):
#             if n%i==0:
#                 print("not prime")
#                 break
#             else:
#                 print("prime")
#
#         else:
#             print("not prime")
#             return
# prime()

#define a function to find bmi value
# def bmi_value():
#     weight = float(input("Enter your weight in kg: "))
#     height = float(input("Enter your height in meters: "))
#     bmi = weight / (height ** 2)
#     print(bmi)
#     return
#
# bmi_value()


# def add(n1,n2):
#     s=n1+n2
#     print(s)
#
#
#     return
# add(30, 40)
# a=int(input("enter a number"))
# b=int(input("enter a number"))
# add(a,b)




#Define using 3 parameters

# p-principal amount
# n-year
# r-rate
#
#
# SI-->p*n*r/100


# def simple_interest(p,n,r):   #Here p,n,r -parameters
#     "Simple Interest Calculation"
#     SI=p*n*r/100
#
#     print("Simple Interest",SI)
#
#     return
#
#
# # simple_interest(1000,2,3)
# amount=int(input("Enter the amount"))
# years=int(input("Enter the years"))
# rate=int(input("Enter the rate"))
#
# simple_interest(amount,years,rate)

#
# def count_ch(string,ch):
#     count = 0
#     for i in string:
#         if i == ch:
#             count += 1
#     print(count)
#     return
#
# # Function call
# count_ch("hello","o")

#using return statement
# def add(n1,n2):
#     s=n1+n2
#     return s
# s=add(7,8)
# print(s)

#define a function to find the area of a circle(using return statement)
# def area(radius):
#     area = 3.14*radius**2
#     return area
# a=area(5)
# print(a)

#define a function to check whether a number is armstrong number
# def check_armstrong(n):
#     sum=0
#     s=str(n)
#     digit=len(s)
#     for i in s:
#         sum=sum+int(i) **digit
#         if sum== n:
#             return True
#
#     else:
#         return False
# s=check_armstrong(153)
# print(s)









