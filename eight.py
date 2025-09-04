'''8. Armstrong Number
Objective: Check if a number equals the sum of its digits raised to the power of the
number of digits.
Input: An integer nnn.
Output: True or False.
Example: 153 is an Armstrong number because 13+53+33=1531^3 + 5^3 + 3^3 =
15313+53+33=153.
Hint: Convert to a string to calculate the length and power.
'''

num = int(input("Enter a number: "))

# Convert number to string to get digits and length
digits = str(num)
power = len(digits)

# Sum of each digit raised to the power
total = sum(int(digit) ** power for digit in digits)

# Check if it's an Armstrong number
if total == num:
    print("True")
else:
    print("False")


'''
Simple Explanation:

str(num) → turns the number into a string so we can loop through each digit.

len(digits) → counts how many digits (used as the power).

int(digit) ** power → raises each digit to that power.

sum(...) → adds all those powered digits.

If that sum equals the original number → ✅ Armstrong number.

Example Outputs:
Input	Output
153	    True
370	    True
9474	True
123	    False
'''
