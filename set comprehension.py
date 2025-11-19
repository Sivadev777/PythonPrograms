# s="hello world"
# new={i for i in s}
# print(new)

#if space is not needed
# new={i for i in s if i!=" "}
# print(new)


#dictionary comprehension
#given a list
# l=[1,2,3,4]
# new={i:i**2 for i in l}
# print(new)
#given a string
#create a dictionary where keys are word and values are length of each word
# s='python is a programming language'
# new={i:len(i) for i in s.split()}
# print(new)
# #Given a list
# l=[1,1,2,3,4,5,6,6,7,7]
# create a new list with no duplicates
# new={i for i in l}
# print(new)
#or
# new={i for i in l if i not in new}
# print(new)

#Given a list
# create a dictionary where keys are index and values are numbers in the given list l
# l = [10, 20, 30, 40]
# new ={i: l[i] for i in range(len(l))}
# print(new)


