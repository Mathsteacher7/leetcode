# 74. Search a 2D Matrix

**Difficulty:** Medium · **Topics:** Array, Binary Search, Matrix · [Problem on LeetCode](https://leetcode.com/problems/search-a-2d-matrix/)

## Problem

Each row of an `m × n` grid is sorted, and each row starts after the previous one ends. Return `True` if `target` is in it, in O(log(m · n)).

```
 1   3   5   7
10  11  16  20
23  30  34  60
```

## Approach 1: find the row, then search it

Two binary searches. First a last-yes search for the last row whose first number is ≤ `target`; then a 704 search inside that row.

```python
top = 0
bottom = len(matrix) - 1
while bottom >= top:
    mid_row = (top + bottom) // 2
    if matrix[mid_row][0] < target:
        top = mid_row + 1
    elif matrix[mid_row][0] > target:
        bottom = mid_row - 1
    else:
        return True
if bottom < 0:
    return False
left = 0
right = len(matrix[bottom]) - 1
while right >= left:
    mid_col = (left + right) // 2
    if matrix[bottom][mid_col] < target:
        left = mid_col + 1
    elif matrix[bottom][mid_col] > target:
        right = mid_col - 1
    else:
        return True
return False
```

## Approach 2: one search over a flat list

Read row by row, the grid is one sorted list of `m · n` numbers. Binary-search positions 0 to `m · n − 1`, and translate each position into a row and a column instead of building the list:

```python
m = len(matrix)                # rows
n = len(matrix[0])             # columns
left, right = 0, m * n - 1
while right >= left:
    mid = (left + right) // 2
    value = matrix[mid // n][mid % n]
    if value < target:
        left = mid + 1
    elif value > target:
        right = mid - 1
    else:
        return True
return False
```

Position `p` is in row `p // n` (how many full rows come before it) and column `p % n` (how far along that row).

## Complexity

- **Time:** O(log m + log n) = O(log(m · n)) for both
- **Space:** O(1)

## What I learned

- **After a last-yes search, the answer is `bottom`, not the last `mid` the loop looked at.** My second loop kept searching `mid_row`, which can be the row below the right one: target 3 looked at row 1, moved `bottom` to 0, and stopped with `mid_row` still 1.
- **`matrix[mid] > target` compares a whole row with a number**, a `TypeError`; it needed `[0]`.
- **Return `True`, not the index.** `return mid_row` for a target found in row 0 returns 0, which counts as `False`.
- **`elif x:` without a comparison checks whether `x` is truthy.** I'd dropped the `> target`.
- **`bottom < 0`** means the target is smaller than everything.
- **Clear names for rows and columns** (`mid_row`, `mid_col`) make grid code much easier to check.
- **`m` rows, `n` columns** is the usual convention for an `m × n` grid.
- **The two versions are equally fast.** The first reads like searching the grid by hand; the second is shorter and shows the flat-list trick with `//` and `%`.
