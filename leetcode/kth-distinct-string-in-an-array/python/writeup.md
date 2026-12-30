# Kth Distinct String in an Array - Solution Writeup

## Approach

Count how many times each string appears, then walk through the array again in the original order and return the `k`-th string with a count of 1.

Two passes are needed: when a string is seen for the first time, it is not yet known whether it will appear again.

## Code Breakdown

```python
        counts = {}
        for s in arr:
            counts[s] = counts.get(s, 0) + 1
```
First pass: count the strings. `counts.get(s, 0)` returns the current count, or `0` if the string has not been seen yet.

```python
        for s in arr:
            if counts[s] == 1:
```
Second pass: go through the array, not the dictionary, to follow the order from the problem. A count of 1 means the string is distinct.

```python
                k -= 1
                if k == 0:
                    return s
```
One fewer distinct string left to find. When `k` reaches zero, this is the answer.

```python
        return ""
```
The array ended before the `k`-th distinct string was found.

## Complexity

`n` is the length of `arr`. Strings have at most 5 characters, so hashing one takes constant time.

- **Time:** O(n) - two passes through the array
- **Space:** O(n) - the dictionary stores up to n strings

Calling `arr.count(s)` for each string would also work, but takes O(n²).

## Example

Input: `arr = ["d","b","c","b","c","a"]`, `k = 2`

After the first pass: `counts = {"d": 1, "b": 2, "c": 2, "a": 1}`

| String | Count | Action | k |
|--------|-------|--------|---|
| d | 1 | Distinct | 1 |
| b | 2 | Skip | 1 |
| c | 2 | Skip | 1 |
| b | 2 | Skip | 1 |
| c | 2 | Skip | 1 |
| a | 1 | Distinct, return `"a"` | 0 |
