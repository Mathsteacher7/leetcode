# 338. Counting Bits

**Difficulty:** Easy · **Topics:** Dynamic Programming, Bit Manipulation · [Problem on LeetCode](https://leetcode.com/problems/counting-bits/)

## Problem

Return a list `ans` of length `n + 1` where `ans[i]` is the number of `1`s in the binary form of `i`, in O(n) and without a built-in bit counter. `n = 5` → `[0, 1, 1, 2, 1, 2]`.

## Approach: reuse the answer for `i // 2`

Dividing by 2 drops the last binary digit (`6 = 110`, `6 // 2 = 3 = 11`). So the ones in `i` are the ones in `i // 2`, plus 1 if the dropped digit was a 1, which is `i % 2`:

```python
result = [0] * (n + 1)
for i in range(n + 1):
    result[i] = result[i // 2] + i % 2
return result
```

`i // 2` is always smaller than `i`, so its answer is already in the list.

## Complexity

- **Time:** O(n), one lookup per number
- **Space:** O(n) for the output

## What I learned

- **"No built-ins" rules out `bin(i).count("1")`** and `i.bit_count()`. LeetCode would accept them, but they skip the point.
- **Look up the answer, not the number.** My first version used `i // 2 + i % 2`: `i // 2` is the number itself, not how many ones it has. The DP step is `result[i // 2]`.
- **`result[i] = ...` only changes a cell that already exists**; `append` creates one. Without building the list first, assigning to `result[i]` raised an `IndexError`. JavaScript would grow the array; Python doesn't. Appending works too, starting from `[0]` and looping from 1.
- **The last binary digit** is `i % 2`, or `i & 1` in bit-manipulation style.
- **The same "earlier cells first" idea as Climbing Stairs and Coin Change.**
