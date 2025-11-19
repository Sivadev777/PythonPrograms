# sum of 1,2,3,4,5
# sum=0          #i=1  true   sum=0+1        i-->2
# i=1            #i=2  true   sum=0+1+2      i-->3
# while i<=5:    #i=3  true   sum=0+1+2+3    i-->4
#    sum=sum+i   #i=4  true   sum=0+1+2+3+4  i-->5
#    i=i+1       #i=5  true   sum=0+1+2+3+4+5 i-->6
#    print(sum)  #i=6  false

#product of first 5 numbers
#1*2*3*4*5
# product=1
# i=1
# while i<=5:
#    product=product*i
#    i=i+1
#    print(product)

#sum of numbers from 200-400
# sum=0
# i=200
# while i<=400:
#    sum=sum+i
#    i=i+1
#    print(sum)

#sum of squres of numbers from 1-10
# sum=0
# i=1
# while i<=10:
#     sum=sum+i**2
#     i=i+1
#     print(sum)
# sum of cubes of numbers from 1-10
# sum=0
# i=1
# while i<=10:
#     sum=sum+i**3
#     i=i+1
#     print(sum)



#product of even numbers from 1-100
# i=2
# product=1
# while(i<=100):
#     product=product*i
#         i=i+2
# print(product)


#sum and count of numbers that are divisible by 3 in the range(1,50)
# i=1
# count=0
# sum=0
# while(i<=50):
#     if(i%3==0):
#         sum=sum+i
#         count=count+1
#     i=i+1
# print(sum,count)

#factorial of a number
# n=int(input("enter the number"))
# fact=1     
# i=1
# while(i<=n):
#     fact=fact*i
#     i=i+1
#     print(fact)
#
#








#multiplication  table of a number
# n=int(input("enter the number"))
# i=1
# while(i<=10):
#       print(n,"*",i,"=",n*i)
#       i=i+1

#factors of a number
# n=int(input("enter the number"))
# i=1
# while(i<=n):
#     if(n%i==0):
#         print(i)
#         i=i+1
