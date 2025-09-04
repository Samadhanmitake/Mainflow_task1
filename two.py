'''2. Odd or Even
Objective: Determine whether a number is odd or even.
Input: A single integer.
Output: "Odd" or "Even".
Hint: Check the remainder when divided by 2 (number % 2 == 0 for even).
'''

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


'''Explanation:

input("Enter a number: ")
👉 This asks the user to type a number.

int(...)
👉 Converts the input from text to an integer.

number % 2
👉 This gets the remainder when the number is divided by 2.

if number % 2 == 0:
👉 If the remainder is 0, it means the number is even.

else:
👉 If the remainder is not 0, then the number is odd.

🧮 Example:

If you type 8, it prints: Even

If you type 5, it prints: Odd'''