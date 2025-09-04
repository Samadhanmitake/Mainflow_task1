'''1. The sum of Two Numbers
 Objective: Write a program to calculate the sum of two numbers.
 Input: Two integers.
 Output: Single integer, their sum.
 Hint: Use the simple addition (+) operator'''

num1=eval(input("enter the first number ="))
num2=eval(input("enter the second number ="))
sum=num1+num2
print(sum)

# Apporch
'''input("enter the first number =")

This shows a message on the screen asking the user to type a number.

Whatever the user types is taken in as text (a string).

2. eval(...)

The eval() function evaluates the text input as if it were a line of Python code.

So if you type 5, eval('5') gives the number 5 (as an integer).

But if you type 5 + 3, it will actually calculate that and return 8!

This makes it very risky if someone types something dangerous.

3. num1 = eval(input(...))

This means: "Ask the user to enter something, evaluate it, and store the result in num1."

4. Same happens with num2.
5. sum = num1 + num2

This line adds the two numbers (or results) together.

The result is stored in the variable sum.

6. print(sum)

This prints the result to the screen.

🧮 Example:

Let’s say the user types:

enter the first number = 10
enter the second number = 20'''
