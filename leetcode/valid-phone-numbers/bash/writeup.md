# Valid Phone Numbers - Solution Writeup

## Approach

Use `grep` with a regular expression that describes the whole line. The two formats differ only in the area code, so that part is an alternation and the rest of the pattern is shared.

## Code Breakdown

```bash
grep -E '^(\([0-9]{3}\) |[0-9]{3}-)[0-9]{3}-[0-9]{4}$' file.txt
```

| Part | Meaning |
|------|---------|
| `grep -E` | Print matching lines, using extended regular expressions |
| `^` | Start of the line |
| `\([0-9]{3}\) ` | Area code as `(xxx)` followed by a space |
| `\|` | Or |
| `[0-9]{3}-` | Area code as `xxx-` |
| `[0-9]{3}-` | Next three digits and a dash |
| `[0-9]{4}` | Last four digits |
| `$` | End of the line |

- With `-E`, plain `(` and `)` create a group, so literal parentheses are escaped as `\(` and `\)`.
- The group is required: without it `|` would split the whole pattern, including `^` and `$`.
- The anchors reject lines that only contain a valid number, such as `0987-123-4567`.

## Complexity

`n` is the total number of characters in the file.

- **Time:** O(n) - each line is scanned once
- **Space:** O(1) - lines are processed one at a time (not counting the line buffer)

## Example

| Line | Result |
|------|--------|
| `987-123-4567` | Printed, matches `xxx-xxx-xxxx` |
| `123 456 7890` | Skipped, spaces instead of dashes |
| `(123) 456-7890` | Printed, matches `(xxx) xxx-xxxx` |
