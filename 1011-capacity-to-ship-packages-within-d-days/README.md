# 1011. Capacity To Ship Packages Within D Days

**Difficulty:** Medium · **Topics:** Array, Binary Search · [Problem on LeetCode](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)

## Problem

Packages must be shipped in order within `days` days, loading each day up to the ship's capacity. Return the smallest capacity that works. `[1, 2, …, 10]`, `days = 5` → 15.

## Approach: binary search on the answer, like 875

- **Range:** the smallest possible capacity is the heaviest package, `max(weights)`, since a package can't be split. The largest ever needed is `sum(weights)`, which ships everything in one day.
- **Check:** for one capacity, fill each day until the next package doesn't fit, then start a new day.
- **Direction:** bigger ships need fewer days, so it's "no, no, yes, yes": find the first yes.

```python
left = max(weights)
right = sum(weights)
while left < right:
    days_needed = 1
    load = 0
    mid = (left + right) // 2
    for weight in weights:
        if load + weight > mid:          # doesn't fit today
            days_needed += 1
            load = 0
        load += weight
    if days_needed <= days:
        right = mid                      # works: try a smaller ship
    else:
        left = mid + 1                   # too small
return left
```

## Complexity

- **Time:** O(n log S), where S is the total weight
- **Space:** O(1)

## What I learned

- **Read what the pointers mean.** I first set the range as 1 to the number of packages, mixing up days with capacity. The pointers are capacities, which are weights.
- **"At most `days`", not "exactly"**: finishing early is fine, so the check is `<=`.
- **Count first, then move the pointers, as two separate steps.** My first version moved `left` and `right` inside the counting loop, for every package. The count only touches `days_needed` and `load`; the pointers move once per capacity, after it.
- **Fresh counters for every capacity**, inside the `while`, and `load = 0` when a new day starts.
- **Return the capacity, `left`**, not `days_needed`.
- **Check the branches.** I had both branches moving `left`, then had them swapped, which climbed to the largest capacity: 55, 16 and 8 instead of 15, 6 and 3.
- **Keep the local file and LeetCode in step.** I'd fixed the swap on LeetCode but not in my file, so "it passes" and "my file is right" weren't the same thing. Running the examples from the problem catches this in seconds.
