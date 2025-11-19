# #find the maximum of three numbers
# n1=int(input("enter number"))
# n2=int(input("enter number"))
# n3=int(input("enter number"))
#
# if(n1>n2 and n1>n3):
#     print("largest is",n1)
# elif(n2>n1 and n2>n3):
#     print("largest is",n2)
# else:
#     print("largest is",n3)


#find the maximum of four numbers
# n1=int(input("enter number"))
# n2=int(input("enter number"))
# n3=int(input("enter number"))
# n4=int(input("enter number"))
# if(n1>n2 and n1>n3 and n1>n4):
#     print("largest is",n1)
# elif(n2>n1 and n2>n3 and n2>n4):
#     print("largest is",n2)
# elif(n3>n1 and n3>n2 and n3>n4):
#     print("largest is",n3)
# else:
#     print("largest is",n4)


# write a program check whether a number is 2 digit,3 digit and 4 digit number
# n=int(input("enter a number"))
# if(10<=n and 99>=n):
#     print("n is 2 digit number")
# elif(100<=n and 999>=n):
#     print("n is 3 digit number")
# elif(1000<=n and 9999>=n):
# else:
#     print("n is 4 digit number")


# write a program to perform arithmetic operation
# n1=int(input("enter first number"))
# n2=int(input("enter second number"))
# operation=input("enter operation +*_/")
# if(operation=="+"):
#     print(n1+n2,"sum")
# elif(operation=="*"):
#     print(n1*n2,"multiplication")
# elif (operation=="/"):
#         print(n1/n2,"division")
# elif(operation=="-"):
#         print(n1-n2,"subtraction")


# write a program to print the grade of a student
# 91<=score<=100    Grade A
# 81<=score<=90     grade B
# 71<=score<=80     grade C
# 61<=score<=70     grade D
# <61               grade E

# score=int(input("enter a number"))
# if(91<=score<=100):
#     print("grade A")
# elif(81<=score<=90):
#     print("grade B")
# elif(71<=score<=80):
#     print("grade C")
# elif(61<=score<=70):
#     print("grade D")
# elif(score<61):
#     print("grade E")

# write a program to print the triangle is isoceles,equilateral or scalene
# a=int(input("enter a number"))
# b=int(input("enter a number"))
# c=int(input("enter a number"))
# if(a==b==c):
#     print("equilateral")
# elif(a==b or a==c or b==c):
#     print("isoceles")
# else:
#     print("scalene")

#write a program to print number of days in a month

# monthname=input("enter a month name")
#using list
# l1=['january','march','may','october','november','december']
# l2=['february','april','june']
# l3=['july','august','september']
# if(monthname in l1):
#     print("31 days")
# elif(monthname in l2):
#     print("29 days")
# elif(monthname in l3):
#     print("30 days")
# else:
#     print("invalid month name")
# using dictionary
# monthname=input("enter a month name")
# d={'january':'31','april':'30','february':'29'}
# if monthname in d:
#     print("number of days",d[monthname])
# else:
#     print("invalid month name")

#write aprogram to check whether a number is  positive even/positive odd/negative even/negative odd
#nested if
# n=int(input("enter the number"))
# if(n>0):
#    if(n%2==0):
#        print("positive even")
#    else:
#        print("positive odd")
#
# else:
#     if(n%2==0):
#         print("negative even")
#     else:
#      print("negative odd")
    


