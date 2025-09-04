'''7. Leap Year Check
Objective: Determine whether a year is a leap year.
Input: An integer year (e.g., 2024).
Output: True if leap year, otherwise False.
Hint: A year is a leap year if divisible by 4 but not by 100 unless divisible by 400'''


year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("True")   
else:
    print("False") 


'''Simple Logic:

A year is a leap year if:

It is divisible by 4 and not divisible by 100

OR it is divisible by 400

🧪 Examples:
Year	Reason	Output
2024	Divisible by 4, not by 100	True
1900	Divisible by 100, not by 400	False
2000	Divisible by 400	True
2023	Not divisible by 4	False'''