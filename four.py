'''4. Fibonacci Sequence
Objective: Generate the first nnn numbers in the Fibonacci sequence (e.g., 0, 1, 1, 2, 3,
5, ...).
Input: Integer nnn.
Output: List of nnn Fibonacci numbers.
Hint: Use a loop where F(n)=F(n−1)+F(n−2)F(n) = F(n-1) + F(n-2)F(n)=F(n−1)+F(n−2).'''


n = int(input("Enter how many Fibonacci numbers you want: "))

a, b = 0, 1  # First two numbers in Fibonacci sequence

for i in range(n):
    print(a, end=" ")  # Print the current number
    a, b = b, a + b     # Move to the next two numbers


'''The sequence starts like this:
0, 1, 1, 2, 3, 5, 8, 13, ...

Each number is the sum of the previous two numbers.
So:

F(0) = 0

F(1) = 1

F(2) = 1 (because 0 + 1)

F(3) = 2 (because 1 + 1)

F(4) = 3 (because 1 + 2), and so on.


Step-by-step Explanation:

n = int(input(...))
→ Get the number of Fibonacci values the user wants.

a, b = 0, 1
→ Start with the first two Fibonacci numbers.

for i in range(n):
→ Loop n times to generate n numbers.

print(a, end=" ")
→ Print the current Fibonacci number (a) on the same line.

a, b = b, a + b
→ Update the values:

a becomes the current b

b becomes the sum of old a + b'''