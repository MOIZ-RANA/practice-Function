# Write a function that checks whether a string is a palindrome.
def palindrome(string):
    if string[::1]==string[::-1]:
        return "word is palindrome"
    else:
        return "not a palindrome"
word="madam"
result=palindrome(word)
print(result)