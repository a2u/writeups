# Add Two Numbers - Solution Writeup

Two solutions:

- `solution.py` - convert the lists to integers, add them, convert the sum back
- `solution_optimal.py` - add digit by digit with a carry, in one pass

`n` and `m` are the lengths of the lists.

## Solution 1: Convert to Integers

### Approach

Collect the digits of each list into a string, reverse it and convert it to an integer. Add the two integers and build a list from the digits of the sum.

### Code Breakdown

```python
        while l1:
            s1 += str(l1.val)
            l1 = l1.next
        num1 = int(s1[::-1])
```
Walk the list and append each digit. The digits are stored in reverse order, so `2 -> 4 -> 3` gives `"243"`, and `[::-1]` turns it into `"342"`. The second list is handled the same way.

```python
        total = num1 + num2
```
Python integers have no fixed size, so numbers with 100 digits do not overflow.

```python
        result = None
        for dig in str(total):
            result = ListNode(int(dig), result)
        return result
```
Each new node is placed in front of the previous ones, so the list comes out in reverse order, as required: `8`, then `0 -> 8`, then `7 -> 0 -> 8`.

### Limitations

- Relies on big integers: with a fixed-size integer type, 100 digits would overflow.
- By default Python refuses to convert between `int` and `str` above 4300 digits. The constraints allow only 100.

## Solution 2: Digit by Digit

### Approach

Column addition. The lists start with the lowest digit, so walk both from the head, add the digits and carry the extra ten to the next step.

### Code Breakdown

```python
        dummy = ListNode()
        tail = dummy
        carry = 0
```
`dummy` is a placeholder before the first node, so the first digit needs no special case. `tail` is the last node of the result.

```python
        while l1 or l2 or carry:
```
Continue while there are digits in either list or a carry is left. Without `carry`, `5 + 5` would give `0` instead of `10`.

```python
            if l1:
                carry += l1.val
                l1 = l1.next
            if l2:
                carry += l2.val
                l2 = l2.next
```
Add the current digits to the carry and move on. A list that has ended is skipped, so different lengths work.

```python
            tail.next = ListNode(carry % 10)
            tail = tail.next
            carry //= 10
```
`carry` now holds the column sum: `% 10` is the digit to write, `// 10` is what goes to the next column.

```python
        return dummy.next
```
Skip the placeholder.

### Complexity

- **Time:** O(max(n, m)) - one pass through both lists
- **Space:** O(1) besides the result list

### Example

Input: `l1 = [2,4,3]`, `l2 = [5,6,4]`

| Step | Digits | Carry in | Sum | Write | Carry out |
|------|--------|----------|-----|-------|-----------|
| 1 | 2 + 5 | 0 | 7 | 7 | 0 |
| 2 | 4 + 6 | 0 | 10 | 0 | 1 |
| 3 | 3 + 4 | 1 | 8 | 8 | 0 |

Output: `[7,0,8]`
