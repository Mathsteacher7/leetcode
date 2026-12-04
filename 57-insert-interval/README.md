# 57. Insert Interval

**Difficulty:** Medium · **Topics:** Array · [Problem on LeetCode](https://leetcode.com/problems/insert-interval/)

## Problem

`intervals` is sorted and has no overlaps. Insert `newInterval`, merging wherever it overlaps, and return a sorted list with no overlaps. `[[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]` with `[4, 8]` → `[[1, 2], [3, 10], [12, 16]]`.

## Approach: one pass, three groups

The list is already sorted, so there's no `sort()` as in 56. Each interval is either **before** the new one, **after** it, or **overlapping** it. Overlapping intervals aren't appended: they're merged into the new interval, which is appended once, when the first interval after it shows up.

```python
result = []
start_new_interval, end_new_interval = newInterval
is_interval_merged = False
for interval in intervals:
    start, end = interval
    if end < start_new_interval:                        # before
        result.append(interval)
    elif start > end_new_interval:                      # after
        if not is_interval_merged:
            result.append([start_new_interval, end_new_interval])
            is_interval_merged = True
        result.append(interval)
    else:                                               # overlapping
        start_new_interval = min(start_new_interval, start)
        end_new_interval = max(end_new_interval, end)
if not is_interval_merged:
    result.append([start_new_interval, end_new_interval])
return result
```

## Complexity

- **Time:** O(n), one pass
- **Space:** O(n) for the result

## What I learned

- **Changing a list in the loop changes the input; reassigning the loop variable doesn't.** `interval[1] = 100` inside `for interval in intervals` changes `intervals`; `interval = [0, 0]` doesn't. The loop variable is a label on the same inner list, the same idea as moving a label vs changing `.next` in linked lists. So I built a new `result` and left the input alone.
- **`intervals[:]` is a shallow copy**: a new outer list holding the same inner lists. `[intervals[:]]` wraps that copy in another list.
- **Any number of intervals can overlap the new one**, so an overlapping interval can't be appended straight away. My first version appended each overlap as it found it, and couldn't join several.
- **Decide the group first, then do only that group's work.** My second version ran the overlap updates on every interval, so `[12, 16]` stretched the new interval to 16 and disappeared into it. `if` / `elif` / `else` puts each interval in exactly one group, and checking "after" before merging compares with the current end.
- **"Before" and "after" can't share a branch**: the merged interval has to go between them.
- **Append the merged interval, not `newInterval`**: `newInterval` itself never changed.
- **The case with nothing after**: `[[1, 5]]` with `[2, 3]` never reaches the "after" branch, so the merged interval is appended after the loop. That also covers an empty list, so no special case is needed.
- **`append` takes one argument**: `append([a, b])`, and `append[...]` with square brackets tries to index the method.
- **Debug prints** showed exactly which interval went missing.
