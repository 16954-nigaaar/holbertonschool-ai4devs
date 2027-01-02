# Bug Snippets Descriptions

## Bug 1 - bug1.py
**Intended Behavior**: Calculate the average of a list of numbers.  
**Issue Type**: Logical Error.  
**Notes**: The function divides the total by 2 instead of the number of elements, producing an incorrect average.

## Bug 2 - bug2.py
**Intended Behavior**: Divide two numbers and return the result.  
**Issue Type**: Runtime Exception.  
**Notes**: The program attempts to divide a number by zero, causing a ZeroDivisionError.

## Bug 3 - bug3.js
**Intended Behavior**: Print the numbers from 1 to 5.  
**Issue Type**: Off-by-one Error.  
**Notes**: The loop condition uses < instead of <=, so it stops before 5, so the last number is missing.

## Bug 4 - bug4.py
**Intended Behavior**: Print a greeting message with the given name.  
**Issue Type**: Syntax Error.  
**Notes**: Closing parentheses are missing in two print statements, causing a syntax error.

## Bug 5 - bug5.py
**Intended Behavior**: Calculate the total price using price and quantity.  
**Issue Type**: Data Type Misuse and Logical Error.  
**Notes**: The program attempts to add a string and an integer, causing a TypeError. It also uses + instead of * to calculate the total.
