#1
# x=123
#
# for i in x:
#     print(i)

#3
# d = {0, 1, 2}
# for x in d.values():
#     print(x)
# d = {0: 'a', 1: 'b', 2: 'c'}
# for i in d:
#     print(i)

# i = 1
# while True:
#     if i%2 == 0:
#         break
#     print(i)
#     i += 2

# for i in range(10):
#     if i == 5:
#         break
#     else:
#         print(i)
# else:
#     print("Here")

# a = [1, 2, 3]
# a = tuple(a)
# a[0]=2
# print(a)
# for i in range(3):
#       if(i>0):
#            print(i*100)

# a = [1, 2]
# print(a * 3)

# dict1 = {'first' : 'sunday', 'second' : 'monday'}
# dict2 = {1: 3, 2: 4}
# dict1.update(dict2)
# print(dict1)

# word = "Python Programming"
# n = len(word)
# word1 = word.upper()
# word2 = word.lower()
# converted_word = ""
# for i in range(n):
#  if i % 2 == 0:
#    converted_word += word2[i]
#  else:
#    converted_word += word1[i]
# print(converted_word)

# a = "4, 5"
# nums = a.split(',')
# x, y = nums
# int_prod = int(x) * int(y)
# print(int_prod)

def tester(*argv):
   for arg in argv:
       print(arg, end = ' ')
tester('Sunday', 'Monday', 'Tuesday', 'Wednesday')