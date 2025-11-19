#given
# s="python is a programming language"
# #find the position of a specific character in a string
# ch=input("enter a character")
# print("position of character",ch,"is",s.index(ch))
# #find the count of a specific character in the string
# ch=input("enter a character")
# print("count of character",ch,"is",s.count(ch))

#given
# s="hello world"
#create a dictionary where keys are characters from string and values are count of each character
#out:{'h':1
# d={}
# for i in s:
#     if i!=" ":
#         d[i]=s.count(i)
# print(d)
#
# #given
# s="python coding is easy and fun"
# # print all the word whose length is greater than 5
# word=s.split()
# for i in word:
#     if(len(i)>5):
#         print(i)

#given
# l1=[12,45,67,89,90]
# l2=[34,78,12,56,45]
# # #find the common elements
# set1=set(l1)
# set2=set(l2)
# print(set1.intersection(set2))
#or
# for i in l1:
#     if i in l2:
#         print(i)
#
# #find the maximum element from the list
# l=[12,45,67,89,90]
# print(max(l))
#
#
#
#
#
# #find the second largest elelment from the list
# l.sort(reverse=True)
#
# print("second_largest",l[-2])
#
#
# #find the minimum element from the list
# l=[12,45,67,89,90]
# # print(min(l))
# #find the second smallest element from the list
# l.sort()
# print("second smallest_element",l[1])
#
# l=[1,1,2,3,3,3,5,6,7,7]
# # create dictionary where keys are numbers and values are count of each number
# d={}
# for i in l:
#     d[i]=l.count(i)
# print(d)
#
#
#
# # #Given
# d={1:['Arun',23,30000],2:['Amal',26,50000],3:['Anu',24,20000],4:['Kiran',27,60000]}
# # find the maximum salary
# l=[]
# for i in d.values():
#     l.append(i[2])
# print(max(l))

#Given
s="python is a programming language"
# #find the maximum length word from string
l=s.split()      #list of words
length=max([len(i) for i in l])  #maximum length from the list of words
for i in l:
    if(len(i)==length):
        print(i)



#given a list
l=[12,45,67,89,23]
#find the maximum value from the list without using max() function
largest=l[0]
for i in l:
    if i>largest:
        largest=i
print(largest)



