# Traffic Signal Color - Solution Writeup

## Approach

Check the rules one by one and return as soon as one matches. The rules do not overlap, so their order does not matter. If none of them matches, the answer is `"Invalid"`.

## Code Breakdown

```python
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
```
Two exact values. `elif` is not needed, because `return` ends the function.

```python
        if 30 < timer <= 90:
            return "Red"
```
Python allows chained comparisons, so the condition looks just like in the statement. It means the same as `timer > 30 and timer <= 90`.

```python
        return "Invalid"
```
Everything else: values from 1 to 29 and above 90.

## Complexity

- **Time:** O(1)
- **Space:** O(1)

## Examples

| timer | Matching rule | Result |
|-------|---------------|--------|
| 60 | `30 < timer <= 90` | `"Red"` |
| 5 | none | `"Invalid"` |
| 0 | `timer == 0` | `"Green"` |
| 30 | `timer == 30` | `"Orange"` |
| 90 | `30 < timer <= 90` | `"Red"` |
| 91 | none | `"Invalid"` |
