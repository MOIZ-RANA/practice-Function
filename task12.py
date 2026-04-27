# Write a function that returns only even numbers from a list.
# def function(num):
#     even=[]
#     for i in num:
#         if i%2==0:
#             even.append(i)
#     return even


def function(num):
    return [list(filter(lambda x: x%2==0, num))]
lists=[1,2,3,45,6,7,8,9]
re=function(lists)
print(re)
