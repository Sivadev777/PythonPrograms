# while else
# i=1
# while i<10:
#       print(i)
#       i=i+1
# else:
#      print("Finished")

#for else
# for i in range(0,10):
#     print(i)
# else:
#     print("Finished")


#check whether a number is prime or not
n=int(input("Enter a number"))
if n>1:
    for i in range(2,n):
          if(n%i==0):
              print("not prime")
              break
    else:
         print("prime")
else:
    print("not prime")  #for 1 and negative numbers







