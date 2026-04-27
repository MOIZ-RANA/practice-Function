# Write a function that counts vowels in a string.
def function(text):
    vowels="aeiou"
    count=0
    for char in text:
        if char in vowels:
            count=count+1
    return count

string="Here iss the truth"
result=function(string)
print(result)