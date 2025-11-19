#Global scope


# x=20  #global variable
#       #it is accessible from anywhere within the program(inside or outside function)
# print("outside function",x)
# def f():
#     print("inside function",x)
# f()
# print("outside function",x)


#Local scope


# def f():
#     x=20  #local variable
#           #can only accessible inside the fuction not outside
#     print("inside function",x)
#
# f()
# print("outside function",x)   #error


# def f1():
#     global x
#     x=20
#
#     print("inside f1",x)
#
# def f2():
#     y=30
#     print(x)
#     print("inside f2",y)
#
# f1()
# f2()



#Non local or Enclosing

def outer():
    x=20  #enclosing or nonlocal
          #can be accessible from both inner and outer function
    print("inside outer",x)
    def inner():
        y=30  #local variables
              #can be accessible from inner function only
        print("inside inner function",x)
    inner()
    print(x)
outer()

#Built in scope
