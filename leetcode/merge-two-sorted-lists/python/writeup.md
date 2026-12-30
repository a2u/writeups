# Merge Two Sorted Lists - Solution Writeup

## Approach

Both lists are sorted, so the smallest remaining node is always at the head of one of them. Compare the two heads, attach the smaller one to the result and move forward in that list. When one list ends, attach the rest of the other one.

No new nodes are created for the result, only the links change.

## Code Breakdown

```python
        dummy = ListNode()
        tail = dummy
```
`dummy` is a placeholder before the first node, so the first step needs no special case. `tail` is the last node of the result.

```python
        while list1 and list2:
```
Compare while both lists have nodes.

```python
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
```
Attach the smaller head to the result and move to the next node in the list it came from.

```python
            tail = tail.next
```
The attached node is now the last one.

```python
        tail.next = list1 or list2
```
At least one list has ended. `or` returns the one that still has nodes, or `None` if both are empty. The rest is already sorted and linked, so it is attached in one step.

```python
        return dummy.next
```
Skip the placeholder.

## Complexity

`n` and `m` are the lengths of the lists.

- **Time:** O(n + m) - each step attaches one node
- **Space:** O(1) - the original nodes are reused, only one placeholder is created

## Example

Input: `list1 = [1,2,4]`, `list2 = [1,3,4]`

| Step | list1 | list2 | Attach | Result |
|------|-------|-------|--------|--------|
| 1 | 1 → 2 → 4 | 1 → 3 → 4 | 1 from list1 | 1 |
| 2 | 2 → 4 | 1 → 3 → 4 | 1 from list2 | 1 → 1 |
| 3 | 2 → 4 | 3 → 4 | 2 from list1 | 1 → 1 → 2 |
| 4 | 4 | 3 → 4 | 3 from list2 | 1 → 1 → 2 → 3 |
| 5 | 4 | 4 | 4 from list1 | 1 → 1 → 2 → 3 → 4 |
| 6 | empty | 4 | the rest of list2 | 1 → 1 → 2 → 3 → 4 → 4 |

Output: `[1,1,2,3,4,4]`
