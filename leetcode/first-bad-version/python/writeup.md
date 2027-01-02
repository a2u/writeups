# First Bad Version - Solution Writeup

## Approach

The versions are always a run of good ones followed by a run of bad ones, so one check in the middle tells which half holds the border. Binary search drops half of the range with every API call.

## Code Breakdown

```python
        left, right = 1, n
        while left < right:
```
The first bad version is always between `left` and `right`, inclusive. The loop runs until only one version remains.

```python
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
```
If `mid` is bad, the first bad version is `mid` itself or something before it. `mid` stays in the range, because it may be the answer.

```python
            else:
                left = mid + 1
```
If `mid` is good, it cannot be the answer, so the search continues right after it. The `+ 1` also prevents an infinite loop: with `left = 4` and `right = 5`, `mid` is 4, and `left = mid` would change nothing.

```python
        return left
```
`left` and `right` have met at the first bad version.

`isBadVersion` is provided by LeetCode, so the solution does not define it.

## Complexity

- **Time:** O(log n) - at most 31 API calls for the largest `n`
- **Space:** O(1)

Checking versions one by one would take O(n) calls, which is over 2 billion in the worst case.

## Example

`n = 5, bad = 4`:

| left | right | mid | Is it bad? | Action |
|------|-------|-----|------------|--------|
| 1 | 5 | 3 | No | `left = 4` |
| 4 | 5 | 4 | Yes | `right = 4` |
| 4 | 4 | - | - | Return 4 |
