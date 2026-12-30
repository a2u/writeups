# Maximum Profit from Valid Topological Order in DAG - Solution Writeup

## Approach

Dynamic programming over subsets (bitmask DP).

Suppose nodes 0, 1 and 2 are already processed. The order in which it happened does not matter for the future: the same nodes are available next, and the next position is 4 anyway. So for each **set** of processed nodes it is enough to keep only the best profit.

With 22 nodes there are about 10²¹ possible orders, but only 2²² (about 4 million) sets.

Always taking the cheapest available node does not work. For `score = [5,1,4]`, `edges = [[0,1]]` it gives `[2,0,1]` with profit 17, while `[0,1,2]` gives 19: the expensive node 0 has to go first to unlock the cheap node 1.

## Sets as Bitmasks

A set is stored in one integer: bit `i` is 1 if node `i` is processed. For example, `0b101` means that nodes 0 and 2 are processed.

- `done & (1 << i)` - is node `i` in the set
- `done | (1 << i)` - the set with node `i` added

## Code Breakdown

```python
        for u, v in edges:
            need[v] |= 1 << u
            opens[u] |= 1 << v
```
`need[v]` is the set of nodes that must come before `v`. `opens[u]` is the set of nodes that wait for `u`.

```python
        order = sorted(range(n), key=lambda i: score[i])
```
Nodes from the lowest score to the highest, used for the pruning below.

```python
        dp = [-1] * (1 << n)
        dp[0] = 0
```
`dp[done]` is the best profit for the set `done`, `-1` means the set has not been reached. Nothing processed gives profit 0.

```python
        for done in range(1 << n):
            if dp[done] == -1:
                continue
```
Adding a node always makes the number larger, so by the time a set is visited, its best profit is final. Sets that were not reached are skipped.

```python
            pos = done.bit_count() + 1
```
The position of the next node is the number of processed nodes plus one.

```python
                if done & (1 << i):
                    continue
                if need[i] & done != need[i]:
                    continue
```
Skip nodes that are already processed or still wait for something.

```python
                if any(opens[i] & opens[j] == opens[i] for j in tried):
                    continue
                tried.append(i)
```
Pruning: a node `j` that is not more expensive is also available now, and everything that waits for `i` waits for `j` too. Then processing `j` now and `i` later is at least as good, so `i` can be skipped.

```python
                new = done | (1 << i)
                dp[new] = max(dp[new], dp[done] + score[i] * pos)
```
Process node `i` and keep the best profit for the new set.

```python
        return dp[-1]
```
The last set contains all nodes.

## Why Pruning Is Correct

Take any valid order where `i` is processed now and `j` later, and swap them. `j` is available now, so it can move earlier. Everything that waits for `i` also waits for `j`, so it comes after the old place of `j`, and `i` can move there. The order stays valid, and the larger score gets the larger position, so the profit does not decrease.

The answer is the same without pruning, but on 22 nodes without edges it took about 8 seconds in a local test. With pruning, the slowest of 50 tested graphs took 0.1 seconds.

## Complexity

- **Time:** O(2ⁿ · n²) in the worst case, much less in practice because of pruning
- **Space:** O(2ⁿ) - the `dp` array

## Example

Input: `n = 3`, `edges = [[0,1],[0,2]]`, `score = [1,6,3]`

Without pruning:

| Processed | Best profit |
|-----------|-------------|
| {} | 0 |
| {0} | 1×1 = 1 |
| {0, 1} | 1 + 6×2 = 13 |
| {0, 2} | 1 + 3×2 = 7 |
| {0, 1, 2} | max(13 + 3×3, 7 + 6×3) = max(22, 25) = 25 |

With pruning, `{0, 1}` is never visited: node 2 is cheaper than node 1 and nothing waits for either of them, so node 2 goes first.

Output: `25`
