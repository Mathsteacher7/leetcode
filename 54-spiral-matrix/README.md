# 54. Spiral Matrix

**Difficulty:** Medium · **Topics:** Array, Matrix, Simulation · [Problem on LeetCode](https://leetcode.com/problems/spiral-matrix/)

## Problem

Return all the elements of an `m × n` matrix in spiral order: along the top, down the right, back along the bottom, up the left, then the same further in.

```
1   2   3   4
5   6   7   8     →   [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
9  10  11  12
```

## Approach: four shrinking boundaries

`top`, `bottom`, `left` and `right` are the rows and columns not read yet, both ends included. Each side fixes one index, loops over the other, then moves its boundary one step in.

| Side | Fixed | Loops over |
|---|---|---|
| Top row | row `top` | columns `left` → `right` |
| Right column | column `right` | rows `top` → `bottom` |
| Bottom row | row `bottom` | columns `right` → `left` |
| Left column | column `left` | rows `bottom` → `top` |

```python
answer = []
top, bottom = 0, len(matrix) - 1
left, right = 0, len(matrix[0]) - 1
while top <= bottom and left <= right:
    for col in range(left, right + 1):
        answer.append(matrix[top][col])
    top += 1
    for row in range(top, bottom + 1):
        answer.append(matrix[row][right])
    right -= 1
    if top <= bottom:
        for col in range(right, left - 1, -1):
            answer.append(matrix[bottom][col])
        bottom -= 1
    if left <= right:
        for row in range(bottom, top - 1, -1):
            answer.append(matrix[row][left])
        left += 1
return answer
```

## Complexity

- **Time:** O(m · n), every element read once
- **Space:** O(1) besides the answer

## What I learned

- **The boundaries are inclusive**, so a side runs `range(left, right + 1)`.
- **Counting down**: `range(right, left - 1, -1)`, with the end one past the last value wanted.
- **Starting the right column at the updated `top`** stops the corner from being read twice.
- **A `while` condition is only checked at the start of each pass.** Without the two inner checks, the 3 × 4 example ended with an extra 6: after the top row used up the last row, `top` was below `bottom`, and the bottom row read it again. When state changes partway through a pass, the later steps need their own checks.
