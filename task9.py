# Write a function that returns the maximum value in a list.
def function(list):
    max_num=0
    for i in list:
        if i>max_num:
            max_num=i
    return max_num
num_list=[2,3,4,51,9]
re=function(num_list)
print(re)