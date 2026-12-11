# 69. Sqrt(x)

**Difficulty:** Easy · **Topics:** Math, Binary Search · [Problem on LeetCode](https://leetcode.com/problems/sqrtx/)

## Problem

Return the square root of a non-negative integer `x`, rounded down, without `**`, `pow` or `math.sqrt`. `8` → 2.

## Approach: binary search for the last yes

The question for a candidate `m` is "does `m * m` fit in `x`?" The answers go "yes, yes, no, no", and the answer is the **last yes**.

```python
right = x
left = 0
while left <= right:
    mid = (right + left) // 2
    if mid * mid <= x:
        left = mid + 1          # mid works; try bigger
    else:
        right = mid - 1         # too big
return right
```

When the loop ends, everything at or below `right` passed and everything from `left` up failed, so `right` is the answer.

## Complexity

- **Time:** O(log x)
- **Space:** O(1)

## What I learned

- **Brackets:** `right + left // 2` is `right + (left // 2)`, because `//` binds tighter than `+`.
- **Decide which side "equal" is on first.** With `mid * mid < x`, an exact square like 4 was treated as too big, so 4 returned 1. `<=` puts it on the yes side.
- **The two shapes of binary search on the answer:**
  - **First yes** (875, 1011, 153): `while left < right`, `right = mid` when it works, `left = mid + 1` when it doesn't; the answer is `left`.
  - **Last yes** (this one): `while left <= right`, `left = mid + 1` when it works, `right = mid - 1` when it doesn't; the answer is `right`.
