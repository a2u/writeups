# Find Center of Star Graph - Solution Writeup

## Approach

The center is part of every edge, and every other node is part of exactly one edge. So the node shared by any two edges is the center, and it is enough to look at the first two.

## Code Breakdown

```python
        a, b = edges[0]
```
Take both nodes of the first edge. One of them is the center.

```python
        if a in edges[1]:
            return a
```
If `a` is also in the second edge, it is the shared node, so it is the center. The edges are undirected, so the center can be in either place of the pair, and `in` checks both.

```python
        return b
```
Otherwise the center is `b`.

The constraints make this safe: `n >= 3` means there are at least two edges, and the input is always a valid star graph.

## Complexity

- **Time:** O(1) - only two edges are checked, regardless of `n`
- **Space:** O(1)

Counting how often each node appears and taking the most frequent one would also work, but takes O(n) time and space.

## Examples

| edges | a, b | Second edge | Is `a` in it? | Center |
|-------|------|-------------|---------------|--------|
| `[[1,2],[2,3],[4,2]]` | 1, 2 | `[2,3]` | No | 2 |
| `[[1,2],[5,1],[1,3],[1,4]]` | 1, 2 | `[5,1]` | Yes | 1 |
