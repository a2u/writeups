# Roman to Integer - Solution Writeup

Two solutions with the same idea:

- `solution.py` - loop with an index
- `solution_short.py` - pairs of neighbours with `zip`

## Approach

Normally the values of the symbols are added. If a symbol is smaller than the next one, it is subtracted: `VI = 5 + 1`, but `IV = -1 + 5`. This single rule covers all six special cases from the problem.

## Solution 1: Loop

```python
        values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
```
Map each symbol to its value.

```python
        for i in range(len(s)):
```
Loop by index, so the next symbol is available as `s[i + 1]`.

```python
            if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
                total -= values[s[i]]
```
There is a next symbol and it is larger: subtract. `and` stops at the first false condition, so `s[i + 1]` is never read past the end.

```python
            else:
                total += values[s[i]]
```
Otherwise add. The last symbol is always added.

## Solution 2: Short

```python
        nums = [values[c] for c in s]
```
Convert all symbols to numbers: `"XIV"` gives `[10, 1, 5]`.

```python
        return sum(-a if a < b else a for a, b in zip(nums, nums[1:] + [0]))
```
`zip` pairs each number with the next one: `(10, 1), (1, 5), (5, 0)`. The extra `0` gives the last number a neighbour that is never larger, so no bounds check is needed. Each `a` is taken with a minus if it is smaller than `b`, and `sum` adds everything up: `10 - 1 + 5 = 14`.

## Complexity

`n` is the length of `s`.

- **Time:** O(n) for both
- **Space:** O(1) for the loop, O(n) for the short version because of the lists

## Example

Input: `s = "MCMXCIV"`

| Symbol | Next | Action | Total |
|--------|------|--------|-------|
| M 1000 | C 100 | + | 1000 |
| C 100 | M 1000 | - | 900 |
| M 1000 | X 10 | + | 1900 |
| X 10 | C 100 | - | 1890 |
| C 100 | I 1 | + | 1990 |
| I 1 | V 5 | - | 1989 |
| V 5 | none | + | 1994 |
