# Palindrome Number - Solution Writeup

## Approach

Convert the number to a string and compare it with its reverse. If both read the same, the number is a palindrome. Negative numbers are rejected right away because of the leading minus sign.

## Code Breakdown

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
        return str(x) == str(x)[::-1]
```
`str(x)` gives the digits as a string, and the slice `[::-1]` walks it backwards with step `-1`, producing a reversed copy. The comparison returns `True` or `False`.

## Complexity

`n` is the number of digits in `x`.

- **Time:** O(n) - converting, reversing and comparing each go through all digits
- **Space:** O(n) - the string and its reversed copy

## Example

| x | str(x) | str(x)[::-1] | Result |
|---|--------|--------------|--------|
| 121 | "121" | "121" | True |
| -121 | - | - | False (negative) |
| 10 | "10" | "01" | False |
