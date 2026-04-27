# Write a function that returns the sum of all elements in a list.
def function(alist):
    sum=0
    for i in alist:
        sum=sum+i
    return sum
lists=[1,3,4,5,6,7]
result=function(lists)
print(result)