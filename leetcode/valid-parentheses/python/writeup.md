# Valid Parentheses - Solution Writeup

## Approach

The bracket that was opened last must be closed first. This is exactly how a stack works: put every open bracket on top, and for every close bracket take the top one and check that the types match. At the end the stack must be empty.

Counting brackets is not enough: `"([)]"` has equal numbers of each type, but the order is wrong.

## Code Breakdown

```python
        pairs = {")": "(", "]": "[", "}": "{"}
```
Map each close bracket to its open bracket.

```python
        stack = []
```
Open brackets that are not closed yet. A Python list works as a stack with `append` and `pop`.

```python
        for c in s:
            if c in pairs:
```
`in` checks the dictionary keys, so this is true for close brackets.

```python
                if not stack or stack.pop() != pairs[c]:
                    return False
```
Invalid if there is nothing to close or the last open bracket has a different type. `not stack` goes first: `or` stops at the first true condition, so `pop()` is never called on an empty list.

```python
            else:
                stack.append(c)
```
Open bracket: put it on top of the stack.

```python
        return not stack
```
An empty stack means everything is closed. For `"(("` the loop finds no errors, but two brackets are left, so the result is `False`.

## Complexity

`n` is the length of `s`.

- **Time:** O(n) - each bracket is added and removed at most once
- **Space:** O(n) - the stack holds all brackets if they are all open

## Examples

Input: `s = "([])"`

| Bracket | Action | Stack after |
|---------|--------|-------------|
| `(` | Push | `(` |
| `[` | Push | `(` `[` |
| `]` | Pop `[`, matches | `(` |
| `)` | Pop `(`, matches | empty |

Output: `true`

Input: `s = "([)]"`

| Bracket | Action | Stack after |
|---------|--------|-------------|
| `(` | Push | `(` |
| `[` | Push | `(` `[` |
| `)` | Pop `[`, does not match | - |

Output: `false`
