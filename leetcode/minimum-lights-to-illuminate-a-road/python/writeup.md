# Minimum Lights to Illuminate a Road - Solution Writeup

## Approach

1. Find which positions are already lit, using a difference array.
2. Walk from left to right and greedily cover the dark positions with additional bulbs.

Marking every position of every bulb directly could take O(n²) steps, which is too slow for `n = 10⁵`. A difference array stores only where each light starts and ends.

## Code Breakdown

```python
        diff = [0] * (n + 1)
```
Marks for the start and end of each light. The extra element holds the mark right after the last position.

```python
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
```
For each working bulb, find the first and last lit positions, limited to the road.

```python
                diff[left] += 1
                diff[right + 1] -= 1
```
One more bulb shines from `left`, and it stops right after `right`.

```python
        for i in range(n):
            current += diff[i]
            lit.append(current > 0)
```
The running sum is the number of bulbs that illuminate position `i`. If it is above zero, the position is lit.

```python
        while i < n:
            if lit[i]:
                i += 1
```
Skip positions that are already lit.

```python
            else:
                count += 1
                i += 3
```
Position `i` is dark: install a bulb at `i + 1`. It covers `i`, `i + 1` and `i + 2`, so jump over all three.

## Why Greedy Works

The first dark position `i` must be covered by a bulb at `i - 1`, `i` or `i + 1`. Everything to the left is already lit, so only positions from `i` onwards matter:

| Bulb at | Illuminates | Useful positions |
|---------|-------------|------------------|
| `i - 1` | `i - 2` to `i` | 1 |
| `i` | `i - 1` to `i + 1` | 2 |
| `i + 1` | `i` to `i + 2` | 3 |

The bulb at `i + 1` covers everything useful that the other two do, and more, so it is never worse. If `i` is the last position, the bulb goes at `i` itself and the count is the same.

## Complexity

- **Time:** O(n) - three passes over the road
- **Space:** O(n) - `diff` and `lit`

## Example

Input: `lights = [0,0,0,2,0]`

The bulb at position 3 illuminates positions 1 to 4:

| Position | 0 | 1 | 2 | 3 | 4 | 5 |
|----------|---|---|---|---|---|---|
| diff | 0 | +1 | 0 | 0 | 0 | -1 |
| current | 0 | 1 | 1 | 1 | 1 | - |
| lit | no | yes | yes | yes | yes | - |

- `i = 0` is dark: `count = 1`, jump to 3.
- `i = 3` and `i = 4` are lit, the road ends.

Output: `1`
