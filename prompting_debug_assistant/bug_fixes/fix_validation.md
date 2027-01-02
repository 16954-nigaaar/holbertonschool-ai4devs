# Fix Validation

All tests were run from the bug_fixes/ folder. Every program exited with code 0.

## Bug 1 – bug1_fixed.py
- **Command**: `python3 bug1_fixed.py`
- **Input**: [10, 20, 30, 40]
- **Expected Output**: 25.0
- **Actual Output**: 25.0
- **Edge Case**: [5] returns 5.0; [] raises "Cannot average an empty list"
- **Fix Confirmation**: ✔ The fix works.

```
Values: [10, 20, 30, 40]
Average: 25.0
```

## Bug 2 – bug2_fixed.py
- **Command**: `python3 bug2_fixed.py`
- **Input**: a=20, b=0
- **Expected Output**: Error: Cannot divide by zero
- **Actual Output**: Error: Cannot divide by zero
- **Edge Case**: a=20, b=4 returns 5.0
- **Fix Confirmation**: ✔ The fix works.

```
Starting division
First: 20
Second: 0
Error: Cannot divide by zero
```

## Bug 3 – bug3_fixed.js
- **Command**: `node bug3_fixed.js`
- **Input**: start=1, end=5
- **Expected Output**: numbers 1 to 5
- **Actual Output**: numbers 1 to 5
- **Fix Confirmation**: ✔ The fix works.

```
Sequence started
1
2
3
4
5
Sequence finished
```

## Bug 4 – bug4_fixed.c
- **Command**: `gcc -Wall -Wextra bug4_fixed.c -o bug4 && ./bug4`
- **Input**: name="Nigar"
- **Expected Output**: Hello, Nigar
- **Actual Output**: Hello, Nigar
- **Compile Check**: no errors or warnings
- **Fix Confirmation**: ✔ The fix works.

```
Hello, Nigar
Welcome to the program
```

## Bug 5 – bug5_fixed.py
- **Command**: `python3 bug5_fixed.py`
- **Input**: price="20", quantity=5
- **Expected Output**: 100.0
- **Actual Output**: 100.0
- **Edge Case**: price="2.5", quantity=4 returns 10.0
- **Fix Confirmation**: ✔ The fix works.

```
Starting calculation
Price: 20
Quantity: 5
Total: 100.0
```
