# Write a function that removes duplicates from a list.
def function(alists):
    return list(dict.fromkeys(alists))
lists=[1,2,1,3,4,5,5,6]
result=function(lists)
print(result)