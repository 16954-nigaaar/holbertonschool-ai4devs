AI Debug Log
Bug 1 – bug1.py

AI Diagnosis: The function divides the total by 2 instead of dividing it by the number of elements in the list. This produces an incorrect average.

Suggested Fix: Change total / 2 to total / len(numbers).

Alternative Fixes Tested: None.

Result: The fix calculates the correct average.

Bug 2 – bug2.py

AI Diagnosis: The program attempts to divide a number by zero, causing a ZeroDivisionError.

Suggested Fix: Check if the divisor is zero before performing division.

Alternative Fixes Tested: None.

Result: The fix prevents division by zero.

Bug 3 – bug3.py

AI Diagnosis: The range function stops before the ending value, so the number 5 is not printed.

Suggested Fix: Change range(1, 5) to range(1, 6).

Alternative Fixes Tested: None.

Result: The program prints all numbers from 1 to 5.

Bug 4 – bug4.py

AI Diagnosis: A closing parenthesis is missing in the print statement, causing a SyntaxError.

Suggested Fix: Add the missing closing parenthesis.

Alternative Fixes Tested: None.

Result: The program runs correctly after fixing the syntax.

Bug 5 – bug5.py

AI Diagnosis: The program attempts to add a string and an integer, causing a TypeError.

Suggested Fix: Convert the string price to an integer using int(price) before adding.

Alternative Fixes Tested: None.

Result: The program calculates the total correctly.
