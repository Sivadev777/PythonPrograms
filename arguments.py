#positional arguments
# def f(name,age):
#     print("name",name)
#     print("age",age)
# f("Arun",23)
# f(23,"Arun")

#keyword arguments
# def f(name,age):
#     print("name",name)
#     print("age",age)
# f(name="Arun",age=23)
# f(age=23,name="Arun")

#default arguments
# def f(name,age=23):
#     print("name",name)
#     print("age",age)
# f("arun")

#Arbitary/variable length

# def f(*args):     #Arbitary non keyword arguments type
#                  #It represents tuple sequence
#     print(args)
# f(10,20)
# f(10,20,30)
# f(1,2,3,4,5,6,7,8,9)
#
#
# def f(**kwargs):  # Arbitary keyword arguments type
#  # It represents dictionary sequence
#    print(kwargs)
# f(a=10,b=20)
# f(c=10,d=20,e=30)
#
# def student_details(**kwargs):
#     print(kwargs)
# student_details(name="arun",age=23)
# student_details(name="akhil",age=20,place="ekm")


#define a function to check whether a number is perfect number or not
# def perfect_number():
#     n=int(input("Enter a number: "))
#     sum=0
#     for i in range(1,n):
#         if n%i==0:
#             sum=sum+i
#     if sum==n:
#             print("perfect number")
#     else:
#         print("Not perfect number")
# perfect_number()

#define a function to convert celsius temperature to farenheit
#celsius---> farenheit   (celsius*9/5)+32)
def temperature():
    celsius_temp=int(input("Enter a number: "))
    farenheit_temp=celsius_temp*9/5+32

    print(farenheit_temp)
temperature()




