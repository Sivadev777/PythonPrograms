

# 1)
#
# major datatypes in python
# *numeric  type
# it includes integer,floating point values and complex numbers
# eg x=10 #integer
#    x=10.5 #float
# *text type
# string-it is defined as a collection of characters(letters,symbols etc)
# eg s="hello world"
# *sequence type
# it includes list[] and tuples()
# eg for list l=[1,2,3] -list is mutable
#    for tuple t=(1,2,3)-tuple is immutable
#
# *mapping type
# it includes dictionary
# dictionary is defined as the collection of key-value pairs
# eg d={'a':1,'b':2,'c':3}
# *set type
# set type is defined as the sequence of not element
# in set type no duplictes is allowed and also it contains immutable elements
# * boolean type
# *none type


#5
# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == j:
#             print(i+1, end=' ')
#         else:
#             print(0, end=' ')
#     print()

#3
# Given a list of words, create a string made of the first letter of each word.



# input=["Python","Is","Great"]
# letter =' '.join(i[0] for i in input)
# print(letter)

#
#4
# def check_sentence(sentence):
#            words=sentence.split()
#            output={}
#            for i in words:
#                if i not in output:
#                    output[i]={"length":len(i),"is_palindrome":i==i[::-1],"count":1}
#                else:
#                    output[i]["count"]=output[i]["count"]+1
#            return output
#
#
# s=check_sentence("Hello World and hai World")
# print(s)

#2

# it is simple line function
# mainly used for simple operation
# it is a nameless function





