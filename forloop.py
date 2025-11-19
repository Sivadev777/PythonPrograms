#given
# s="python is a programming language"
# # # print each character in the given string
# vowels='aeiou'
# for i in s:
#     if i not in vowels and i!=" ":
#      print(i)

# #given a list
# l=[23,56,89,12,90,13,60]
# # print each numbers greater than 50
# for i in l:
#   if(i>50):
#      print(i)
# print()


#given a list
#print the colores whose length is less than 5
# l=['red','green','orange','yellow','blue']
# for i in l:
#     if len(i)<5:
#         print(i)



#Given a dictionary

# d={'country1':'India','country2':'Nepal','country3':'NewZealand','country4':'Iceland','country5':'Australia'}
# print country names
# for i in d.values():
#         if("land" in i):
#            print(i)

#Givem a list
# l=['arun',34,'hello',9.8]
# for i in l:
#     if type(i)==str:
#         print(i)
#print string values ONLY



#PRINT series 1-10
# for i in range(1,11):
#     print(i)

#1,3,5,7,9,11
# for i in range(1,12,2):
#     print(i)

#10,20,30.....100
# for i in range(10,101,10):
#     print(i)

#8,6,4,2,0
# for i in range(8,-1,-2):
#     print(i)
#1,4,9,16,25,36
# for i in range(1,7):
#      print(i**2)

#10,9,8,...-1
# for i in range(10,-2,-1):
#     print(i)

#sum of numbers in the range (1,20)
# sum=0
# i=1
# while i<=20:
#     sum=sum+i
#     i=i+1
#     print(sum)

#given a dictionary
# sum of numbers which are divisible by 3
# d={'num1':46,'num2':89,'num3':60,'num4':12,'num5':67}
# sum=0
# for i in d.values():
#     if(i%3==0):
#         sum=sum+i
# print(sum)

#Given l=[11,34,67,23,90]
# sum of all numbers greater than 50
# sum=0
# l=[11,34,67,23,90]
#
# for i in l:
#     if i>50:
#      sum=sum+i
# print(sum)


#Given a dictionary

# d={'arun':34,'amal':56,'anu':23,'kiran':32}
# # find the average age
# sum=0
# avg=0
# for i in d.values():
#     sum=sum+i
#     avg=sum/len(d)   #total/no of items
#     print(avg)



#factorial of a number using for loop
# n=int(input("enter the number"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)

#factors of a number
# n=int(input("enter the number"))
# for i in range(1,n+1):
#    if(n%i==0):
#       print(i)

# # multiplication table of a number
# n=int(input("enter the number"))
# for i in range(1,11):
#         print(n, "*", i, "=", n * i)


