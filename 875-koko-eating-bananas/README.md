# 875. Koko Eating Bananas

**Difficulty:** Medium · **Topics:** Array, Binary Search · [Problem on LeetCode](https://leetcode.com/problems/koko-eating-bananas/)

## Problem

Koko eats from one pile per hour, up to `k` bananas. Return the smallest whole-number speed `k` that finishes all `piles` within `h` hours. `[3, 6, 7, 11]`, `h = 8` → 4.

## Approach: binary search on the answer

The possible speeds go from 1 to `max(piles)`; faster than the biggest pile can't save any hours. If speed `k` works, every faster speed works too, so the speeds go "no, no, yes, yes", and the answer is the **first yes**.

```python
right = max(piles)
left = 1
while left < right:
    total_hours = 0
    k = (right + left) // 2
    for p in piles:
        total_hours += (p + k - 1) // k      # hours for this pile, rounded up
    if total_hours <= h:
        right = k                            # works: keep it, try slower
    else:
        left = k + 1                         # too slow
return right
```

## Complexity

- **Time:** O(n log m), where m is the biggest pile: about log m speeds, each checking n piles
- **Space:** O(1)

## What I learned

- **Binary search is "guess the number" played well**: always guess the middle, and each answer throws away half. It needs every check to say which half to throw away. Here that comes from the speeds being ordered, not from a sorted list.
- **Binary search on the answer** is the new pattern: search the range of possible answers, with a function that checks one of them.
- **Rounding up:** `math.ceil(p / k)`, or `(p + k - 1) // k` with whole numbers only.
- **`total_hours` starts at 0 inside the `while`**, once per speed. Set outside, the hours for every speed tried piled up. And `=` instead of `+=` kept only the last pile.
- **The first-yes shape**: `while left < right`, `right = mid` when it works, `left = mid + 1` when it doesn't. `left = k` could loop forever when `left` and `right` are next to each other, because `k` equals `left`. My first version also had the two moves the wrong way round.
