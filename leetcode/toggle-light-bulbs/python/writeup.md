# Toggle Light Bulbs - Solution Writeup

## Approach

Keep a set of the bulbs that are currently on. Each element of `bulbs` flips one bulb: remove it from the set if it is there, add it otherwise. At the end, the set holds exactly the bulbs that are on.

## Code Breakdown

```python
        on = set()
```
All bulbs are off at the start, so the set is empty.

```python
        for bulb in bulbs:
            if bulb in on:
                on.remove(bulb)
            else:
                on.add(bulb)
```
A bulb in the set is on, so it is switched off. Any other bulb is off, so it is switched on.

```python
        return sorted(on)
```
Sets have no order, so the result has to be sorted. `sorted` returns a list, and for an empty set it returns `[]`, as required.

## Complexity

- **Time:** O(n log n) - one pass over the array, then sorting
- **Space:** O(n) - the set of bulbs that are on

## Example

`bulbs = [10,30,20,10]`:

| bulb | Was it on? | On after the step |
|------|------------|-------------------|
| 10 | No | 10 |
| 30 | No | 10, 30 |
| 20 | No | 10, 30, 20 |
| 10 | Yes | 30, 20 |

Sorted result: `[20,30]`.
