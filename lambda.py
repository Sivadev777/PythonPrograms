#lambda



#addition of two numbers
# s=lambda a,b:a+b
# print(s(3,5))

#define lambda functions to read the name from a dictionary
# d={"name":"arun","age":23}
#
# s=lambda x:x["name"]
# print(s(d))
#
# #define lambda function to read the author from a list
# l=['book','john',300,'english']
# s=lambda x:x[1]
# print(s(l))
# #define a function to print the first letter from a string
# s=lambda x:x[0]
# print(s("python"))
#
# #addition of three numbers
# s=lambda a,b,c:a+b+c
# print(s(1,2,3))
#
# #define a lambda function to find cube of a number
# s=lambda x:x**3
# print(s(3))




#Map function




# l=[1,2,3,4]
# print(list(map(lambda x: x**2,l)))
# print(set(map(lambda x: x**2,l)))
# print(tuple(map(lambda x: x**2,l)))

#create alist of cubes from the given list
# l=[1,2,3,4]
# print(list(map(lambda x: x**3,l)))
#create a list of cubes from the given list
# l=[1,2,3,4]
# print(list(map(lambda x:x**3,l)))

#create a list of names
# l=[{'name':'arun','age':23},{'name':'amal','age':24},{'name':'jack','age':25}]
# print(list(map(lambda x:x['name'],l)))


# #create a list of authors
# d=[['book1','john',200],['book2','mike',300],['book3','sam',500]]
# print(list(map(lambda x:x[1],d)))
#
# #create a list of length
# colors=['red','green','orange','yellow','blue']
# print(list(map(lambda x:len(x),colors)))
# #
# # #create of list of square roots
# l=[36,81,49,16]
# print(list(map(lambda x:x**0.5,l)))




#FILTER


#
# l=[34,77,15,90,56]
# #create even values
# print(list(filter(lambda x:x%2==0,l)))
#
# #create a list of odd values
# print(list(filter(lambda x:x%2!=0,l)))
#
# #create a list of numbers greater than 50
# print(list(filter(lambda x:x>50,l)))
#
# # create of list of numbers that are divisible by 3
# print(list(filter(lambda x:x%3==0,l)))
# # create a list of even numbers greater than 50
# print(list(filter(lambda x:x>50 and x%2==0,l)))



#REDUCE



# l=[1,2,3,4]
# #sum of given sequence
# import functools
# print(functools.reduce(lambda x,y:x+y,l))

#give a list
# l=[12,-4,78,-34,90,45,16,26,-2,-11,3]
# #sum of positive even numbers
# import functools
# print(functools.reduce(lambda x,y:x+y if y>0 and y%2==0 else x,l ))
#
#
# #sum of positive odd numbers
# import functools
# print(functools.reduce(lambda x,y:x+y if y>0 and y%2!=0 else x,l))
#
# #sum of  negative even numbers
# import functools
# print(functools.reduce(lambda x,y:x+y if y<0 and y%2==0 else x,l,0))
# #sum of negative odd numbers
# import functools
# print(functools.reduce(lambda x,y:x+y if y<0 and y%2!=0 else x,l,0))
# #count of positive numbers
# import functools
# print(functools.reduce(lambda x,y:x+1 if y>0 else x,l,0))
# #count of negative numbers
# print(functools.reduce(lambda x,y:x+1 if y<0 else x,l,0))
#
# #Given a list
# l=['python','coding','is','easy','and','fun']
#
# # create a string "python coding is easy and fun"  from the given list
# #
# string="  ".join(l)
# print(string)
#
# Q1.
# phone_book={'john':['8592790000','john@gmail.com],'Bob':['7994880000','bob@gmail.com','Tom':['9749552647','tom@gmail.com']}
phone_book={'john':['8592790000','john@gmail.com'],'Bob':['7994880000','bob@gmail.com'],'Tom':['9749552647','tom@gmail.com']}
# Extract all email address using map()function
print(list(map(lambda x:x[1],phone_book.values())))

#Q2
l=[10,'hello',9.8,'abc',11.2,'arun']

# #count of floating point values
import functools
print(functools.reduce(lambda x,y:x+1 if type(y)==float else x,l,0))