# Palindrome Number - Solution Writeup

Two solutions:

- `solution.py` - compare the string with its reverse, the fastest in Python
- `solution_math.py` - reverse half of the digits, no string conversion (follow-up)

`n` is the number of digits in `x`.

## Solution 1: String

### Approach

Convert the number to a string and compare it with its reverse. If both read the same, the number is a palindrome. Negative numbers are rejected right away because of the leading minus sign.

### Code Breakdown

```python
class Solution:
    def isPalindrome(self, x: int) -> bool:
```
LeetCode format - method inside `class Solution`.

```python
        if x < 0:
            return False
```
A negative number is never a palindrome: `-121` reversed is `121-`.

```python
        s = str(x)
```
Convert once and reuse the result, so the conversion is not repeated.

```python
        return s == s[::-1]
```
The slice `[::-1]` walks the string backwards with step `-1`, producing a reversed copy. The comparison returns `True` or `False`.

### Complexity

- **Time:** O(n) - converting, reversing and comparing each go through all digits
- **Space:** O(n) - the string and its reversed copy

### Example

| x | s | s[::-1] | Result |
|---|---|---------|--------|
| 121 | "121" | "121" | True |
| -121 | - | - | False (negative) |
| 10 | "10" | "01" | False |

## Solution 2: Math

### Approach

Take digits from the end of `x` and build the reversed second half in `half`. Stop in the middle of the number and compare the two halves.

### Code Breakdown

```python
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
```
Negative numbers are never palindromes. A number ending in `0` would have to start with `0`, which is only possible for `0` itself. Without this check `10` would end with `x = 0`, `half = 1` and wrongly return `True`.

```python
        half = 0
        while x > half:
```
`x` shrinks while `half` grows, so the loop stops around the middle of the number.

```python
            half = half * 10 + x % 10
            x //= 10
```
`x % 10` is the last digit: append it to `half`, then drop it from `x`.

```python
        return x == half or x == half // 10
```
With an even number of digits the halves are equal. With an odd number the middle digit ends up in `half`, and `half // 10` drops it.

### Complexity

- **Time:** O(n) - about n / 2 iterations
- **Space:** O(1) - only one extra integer

### Example

Input: `x = 1221`

| Step | x | half |
|------|---|------|
| start | 1221 | 0 |
| 1 | 122 | 1 |
| 2 | 12 | 12 |

`x == half`, return `True`.

Input: `x = 121`

| Step | x | half |
|------|---|------|
| start | 121 | 0 |
| 1 | 12 | 1 |
| 2 | 1 | 12 |

`x == half // 10`, return `True`.

## Comparison

| | String | Math |
|---|--------|------|
| Time | O(n) | O(n) |
| Space | O(n) | O(1) |
| Speed in Python | faster | about 2 times slower on 10-digit numbers |

The math version does fewer steps, but each one runs in the Python interpreter, while `str()` and slicing run in C.
