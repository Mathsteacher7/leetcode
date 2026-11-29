# 300. Longest Increasing Subsequence

**Difficulty:** Medium · **Topics:** Array, Binary Search, Dynamic Programming · [Problem on LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/)

## Problem

Return the length of the longest strictly increasing subsequence of `nums`. A subsequence keeps the order but can skip elements. `[10, 9, 2, 5, 3, 7, 101, 18]` → 4, for example `2, 3, 7, 101`.

## Approach: dynamic programming, "ending at `i`"

`best[i]` is the length of the longest increasing subsequence that **ends exactly at index `i`**. Every number on its own has length 1. A subsequence ending at an earlier `j` can be extended by `nums[i]` when `nums[j] < nums[i]`, so `best[i]` is the largest `best[j] + 1` over all such `j`.

```python
best = [1] * len(nums)
for i in range(1, len(nums)):
    for j in range(i):
        if nums[j] < nums[i]:
            best[i] = max(best[j] + 1, best[i])
return max(best)
```

## Complexity

- **Time:** O(n²), every pair `j < i` compared once
- **Space:** O(n)

## What I learned

- **The same loop shape as 139:** for each `i`, look back at every earlier `j`. And the same "try every previous step, keep the best" as 322, with `max` instead of `min`.
- **The comparison is `nums[j] < nums[i]`.** I first had it the other way round. `j` is the earlier index, where the subsequence currently ends, so the number being added has to be bigger.
- **"The largest of `best[j] + 1` over every `j`"** means the biggest of all those candidates, built up inside the `j` loop two at a time: `best[i] = max(best[i], best[j] + 1)`.
- **The answer is `max(best)`, not the last cell.** The longest subsequence can end anywhere: `[1, 2, 3, 0]` gives `[1, 2, 3, 1]`.
- **No `+ 1` on the table size here.** I carried `range(1, len(nums) + 1)` over from 139 and got an `IndexError`. When cell `i` means "the first `i` items" (139, 322), the table needs an extra cell for "none". When it means "ending at item `i`", it has one cell per item.
- **Equal numbers don't count as increasing**: `[7, 7, 7, 7]` → 1.

## Alternative: O(n log n) with binary search

Keep a list `tails` where `tails[k]` is the smallest last number of any increasing subsequence of length `k + 1` found so far. It stays sorted, so for each `x`, `bisect.bisect_left(tails, x)` finds the first value `>= x`: replace it, or append `x` if there is none. The answer is `len(tails)`. I've left this one to come back to.
