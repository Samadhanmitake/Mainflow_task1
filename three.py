'''3. Factorial Calculation
Objective: Compute the factorial of a given number nnn (i.e., n!=n×(n−1)×⋯×1n! = n
\times (n-1) \times \dots \times 1n!=n×(n−1)×⋯×1).
Input: A single integer nnn.
Output: Integer value of n!n!n!.
Hint: Use a loop or math.factorial library'''


n = int(input("Enter a number: "))

factorial = 1  # Start with 1, because multiplying by 0 gives 0

for i in range(1, n + 1):  # Loop from 1 to n (inclusive)
    factorial = factorial * i  # Multiply each number into factorial

print("Factorial of", n, "is", factorial)



'''Explanation:

input("Enter a number: ")
→ Asks the user to enter a number (like 5).

int(...)
→ Converts the input from text to an integer.

factorial = 1
→ We start with 1 because factorial is a product (not a sum), and multiplying by 1 doesn’t change the result.

for i in range(1, n + 1):
→ This loop goes from 1 to n.
For example, if n = 5, it will loop: 1, 2, 3, 4, 5.

factorial = factorial * i
→ Multiplies each number to build the factorial.
Like: 1 * 2 * 3 * 4 * 5 = 120

print(...) '''


