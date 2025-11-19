# A toy vendor supplies three types of toys:

# Battery Based Toys, Key-based Toys, and Electrical Charging Based Toys.

# The vendor gives a discount of 10% on orders for battery-based toys if the order is for more than Rs. 1000.

# On orders of more than Rs. 100 for key-based toys,a discount of 5% is given,

# and a discount of 10% is given on orders for electrical charging based toys of value more than Rs. 500.

# Assume that the numeric codes 1,2 and 3 are used for battery based toys, key-based toys, and electrical charging based toys respectively.

# Write a program that reads the product code and the order amount and prints out the net amount that the customer is required to pay after the discount.

product_code=int(input("1.battery,2.key,3.electrical"))
amount=int(input("enter price amount"))
if(product_code==1):
    if(amount>1000):
        print("bill amount",amount*90/100)
    else:
        print("bill amount",amount)
elif(product_code==2):
        if(amount>100):
            print("bill amount",amount*95/100)
        else:
            print("bill amount",amount)
elif(product_code==3):
        if(amount>500):
            print("bill amount",amount*90/100)
else:
            print("invalid amount")
