# Bug Reports

## Bug Report – bug1.py
- **Summary**: The function returns an incorrect average.
- **Root Cause**: The total was divided by 2 instead of the number of elements.
- **Resolution**: AI suggestion: use `sum(numbers) / len(numbers)` and reject an empty list. Manual edits: none.
- **Lesson Learned**: Avoid hardcoded values and test the result by hand.

## Bug Report – bug2.py
- **Summary**: The program crashes during division.
- **Root Cause**: The divisor was 0 and was not checked.
- **Resolution**: AI suggestion: check `b == 0`, raise ValueError and handle it with try/except. Manual edits: none.
- **Lesson Learned**: Validate input before using it.

## Bug Report – bug3.js
- **Summary**: The number 5 is not printed.
- **Root Cause**: The loop condition `number < end` excludes the end value.
- **Resolution**: AI suggestion: change the condition to `number <= end`. Manual edits: none.
- **Lesson Learned**: Always check the first and last values of a loop.

## Bug Report – bug4.py
- **Summary**: The program does not run because of a syntax error.
- **Root Cause**: Two print() calls were missing a closing parenthesis.
- **Resolution**: AI suggestion: add the parentheses, rename `a` to `greet` and remove extra lines. Manual edits: none.
- **Lesson Learned**: Check matching brackets and use clear function names.

## Bug Report – bug5.py
- **Summary**: The total price calculation raises TypeError.
- **Root Cause**: A string was added to an integer, and + was used instead of *.
- **Resolution**: AI suggestion: use `float(price) * quantity`. Manual edits: none.
- **Lesson Learned**: Check data types and the formula together.
