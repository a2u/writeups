# Second Largest Digit in a String - Solution Writeup

## Approach

Repeated digits count once, so collect the digits into a set. If it holds fewer than two digits, there is no second largest one. Otherwise, sort the set and take the second digit from the end.

## Code Breakdown

```python
        digits = set()
        for char in s:
            if char.isdigit():
                digits.add(int(char))
```
Go through the string, skip the letters and store each digit as a number. The set drops duplicates, so `"1111"` gives just `{1}`.

```python
        if len(digits) < 2:
            return -1
```
With no digits or only one distinct digit, the second largest does not exist.

```python
        return sorted(digits)[-2]
```
`sorted` returns a list in ascending order. The largest digit is at index `-1`, the second largest at `-2`.

## Complexity

- **Time:** O(n) - one pass over the string; sorting takes constant time, because there are at most 10 distinct digits
- **Space:** O(1) - the set holds at most 10 digits

## Examples

| s | Distinct digits | Result |
|---|-----------------|--------|
| `"dfa12321afd"` | 1, 2, 3 | 2 |
| `"abc1111"` | 1 | -1 |
