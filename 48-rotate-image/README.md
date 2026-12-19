# 48. Rotate Image

**Difficulty:** Medium · **Topics:** Array, Math, Matrix · [Problem on LeetCode](https://leetcode.com/problems/rotate-image/)

## Problem

Rotate an `n × n` matrix 90° clockwise, in place.

```
1 2 3        7 4 1
4 5 6   →    8 5 2
7 8 9        9 6 3
```

## Approach: transpose, then mirror each row

A 90° rotation is two simpler moves that are easy to do in place:

1. **Transpose** (swap rows and columns): `1 4 7 / 2 5 8 / 3 6 9`
2. **Mirror each row**: `7 4 1 / 8 5 2 / 9 6 3`

```python
n = len(matrix)
for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
for row in matrix:
    row.reverse()
```

## Complexity

- **Time:** O(n²)
- **Space:** O(1) extra

## What I learned

- **Transpose only above the diagonal.** Swapping every `(i, j)` pair would swap each one twice and undo itself; the diagonal never moves.
- **`range(i + 1, n)` is tidier than looping over everything with `if j > i`**: the loop only visits the pairs it needs.
- **The tuple swap** does both assignments at once.
- **`row.reverse()` changes the row in place and returns `None`**, so it goes on its own line. `row` is a label on the real row, so reversing it changes the matrix.
- **The geometry did the thinking**: a reflection in the diagonal, then a reflection in the vertical axis, is a rotation.
