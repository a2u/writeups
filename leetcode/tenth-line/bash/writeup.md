# Tenth Line - Solution Writeup

## Approach

Use `sed` with a line address: turn off the default output and print only line 10.

## Code Breakdown

```bash
sed -n '10p' file.txt
```

| Part | Meaning |
|------|---------|
| `sed` | Stream editor, processes the file line by line |
| `-n` | Do not print every line automatically |
| `10` | Address: apply the command to line 10 only |
| `p` | Print the current line |

Without `-n` the whole file would be printed, with line 10 appearing twice.

## Complexity

`n` is the total number of characters in the file.

- **Time:** O(n) - `sed` reads the file to the end, even after printing line 10
- **Space:** O(1) - lines are processed one at a time (not counting the line buffer)

## Notes

**Less than 10 lines:** line 10 never comes, so nothing is printed.

**Other solutions:**

```bash
awk 'NR == 10' file.txt
```
`NR` is the current line number. A condition without an action prints the line.

```bash
tail -n +10 file.txt | head -n 1
```
Print everything starting from line 10, then keep only the first line. The reverse order, `head -n 10 file.txt | tail -n 1`, is wrong for short files: it prints the last line instead of nothing.

```bash
sed -n '10{p;q;}' file.txt
```
Same as the main solution, but `q` quits right after line 10, which is faster on large files.
