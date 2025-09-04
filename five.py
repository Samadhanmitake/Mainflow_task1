'''5. Reverse a String
Objective: Reverse the characters in a string.
Input: A string.
Output: The reversed string.
Hint: Use slicing ([::-1]) or loop through characters.

'''

text = input("Enter a string: ")
reversed_text = text[::-1]
print("Reversed string:", reversed_text)



'''Explanation:

input("Enter a string: ")
 Asks the user to type a word or sentence.
For example: "hello"

text[::-1]
 This is Python slicing.
It means:

Start from the end of the string

Go backwards one character at a time

Until the beginning

So:

"hello"[::-1] → "olleh"

print(...)'''
