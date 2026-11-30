# 128. Longest Consecutive Sequence

**Difficulty:** Medium · **Topics:** Array, Hash Table, Union Find · [Problem on LeetCode](https://leetcode.com/problems/longest-consecutive-sequence/)

## Problem

Return the length of the longest run of consecutive whole numbers in an unsorted list, in O(n), so without sorting. `[100, 4, 200, 1, 3, 2]` → 4 (1, 2, 3, 4).

## Approach: a set, and only start from the first number of a run

Put the numbers in a set, so "is `x + 1` here?" is O(1). Then walk up from each number that **starts** a run: one whose `num - 1` isn't in the set.

```python
nums_as_set = set(nums)
sequence_length = 0
for num in nums_as_set:
    if num - 1 in nums_as_set:
        continue                      # in the middle of a run
    start = num
    end = num
    while end + 1 in nums_as_set:
        end += 1
    sequence_length = max(sequence_length, end - start + 1)
return sequence_length
```

## Complexity

- **Time:** O(n). Building the set is one pass, and each number is walked over by one `while` loop at most, its own run's.
- **Space:** O(n) for the set

## What I learned

- **Why a set is fast.** A list checks items one at a time, O(n). A set hashes each item to a slot, and a lookup goes straight to that slot, O(1) on average: pigeonholes by name instead of reading the register from the top. Sets also drop duplicates and keep no order.
- **Building the set is O(n) time and O(n) space**, which still fits the O(n) limit.
- **`my_set.remove(x)` raises a `KeyError` if `x` is missing; `my_set.discard(x)` doesn't.**
- **Walking needs a `while`, not an `if`.** My first version only looked one step each way, so a run of four was never measured whole.
- **A `while` must change what its condition checks.** `while num + 1 in nums_as_set: end = num + 1` never ended: `num` never changed. Checking and moving `end` fixes it.
- **Only start from the first number of a run.** Without the `num - 1` check, every number in a run walks to its end, which is O(n²). One O(1) check makes it O(n). I'd thought about removing visited numbers from the set instead; that works too, but the check is simpler.
- **Loop over the set, not the list**, so duplicates aren't walked twice.
- **The length of a run from `start` to `end` is `end - start + 1`**, and an empty list must give 0, so the best starts at 0.
