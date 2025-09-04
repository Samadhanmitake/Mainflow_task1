'''6. Palindrome Check
Objective: Check if a string reads the same backward as forward.
Input: A string.
Output: True or False.
Hint: Compare the string with its reversed version.'''

text = input("Enter a string: ")

text = text.replace(" ", "").lower()

is_palindrome = text == text[::-1]

print("Is palindrome?", is_palindrome)


'''
Explanation:

input(...)
→ Ask the user to type a string.

.replace(" ", "")
→ Removes any spaces from the string.

.lower()
→ Converts the string to all lowercase (so "Madam" becomes "madam").

text[::-1]
→ Reverses the string.

text == text[::-1]
→ Checks if the original string is the same as the reversed string.

print(...)
→ Shows True if it's a palindrome, False if not.
'''
