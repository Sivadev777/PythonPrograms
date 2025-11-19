# #program discount of toys
#
#
# product_code=int(input("1.battery,2.key,3.electrical"))
# amount=int(input("enter price amount"))
# if(product_code==1):
#     if(amount>1000):
#         print("bill amount",amount*90/100)
#     else:
#         print("bill amount",amount)
# elif(product_code==2):
#         if(amount>100):
#             print("bill amount",amount*95/100)
#         else:
#             print("bill amount",amount)
# elif(product_code==3):
#         if(amount>500):
#             print("bill amount",amount*90/100)
# else:
#             print("invalid amount")







# write a program to find body mass index
weight=float(input("enter weight in kg"))
height=float(input("enter height in m"))
bmi= weight/height
if(bmi<=18.4):
    print("underweight")
elif(18.5<=bmi<=24.9):
    print("normal")
elif(25.0<=bmi<=39.9):
    print("overweight")
elif(bmi>=40):
    print("obese")