# Longest Common Prefix - Solution Writeup

## Approach

Vertical scanning: compare the first letter of all strings, then the second, and so on. Stop at the first mismatch.

The common prefix is a prefix of every string, including the first one. So the answer is always some beginning of the first string, and the task is to find where to cut it.

## Code Breakdown

```python
        first = strs[0]
```
Use the first string as the reference.

```python
        for i in range(len(first)):
            for s in strs:
```
For each letter position, check all strings.

```python
                if i == len(s) or s[i] != first[i]:
                    return first[:i]
```
Stop if the string `s` has ended or its letter is different, and return everything that matched before position `i`. The length check goes first: `or` stops at the first true condition, so `s[i]` is never read past the end.

```python
        return first
```
No mismatch was found, so the whole first string is the common prefix.

## Complexity

`n` is the number of strings, `m` is the length of the first string.

- **Time:** O(n · m) - in the worst case every letter position is checked in every string
- **Space:** O(1) besides the returned string

## Example

Input: `strs = ["flower","flow","flight"]`

| i | flower | flow | flight | Action |
|---|--------|------|--------|--------|
| 0 | f | f | f | Continue |
| 1 | l | l | l | Continue |
| 2 | o | o | i | Mismatch, return `first[:2]` |

Output: `"fl"`

## Edge Cases

| Input | Output | Why |
|-------|--------|-----|
| `["", "b"]` | `""` | The first string is empty, the loop does not run |
| `["a"]` | `"a"` | One string is its own prefix |
| `["ab", "a"]` | `"a"` | The second string ends at `i = 1` |
