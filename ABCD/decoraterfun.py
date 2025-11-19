# def decorater(fun):
#     def inner(a,b):
#         if a<b:
#             a,b=b,a
#         return fun(a,b)
#     return inner
#
# @decorater
# def sub(a,b):
#     # if a<b:
#     #     a,b=b,a
#     return a-b
# print(sub(10,5))
# print(sub(5,10))

#write a decorater function to check whether the second operand is zero before division
def decorate(fun):
    def wrapper(a,b):
        if b==0:
            return "error"
        else:
            return fun(a,b)
    return wrapper

@decorate

def div(a,b):
    return a/b
print(div(6,3))