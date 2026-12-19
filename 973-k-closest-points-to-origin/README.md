# 973. K Closest Points to Origin

**Difficulty:** Medium · **Topics:** Array, Math, Heap (Priority Queue) · [Problem on LeetCode](https://leetcode.com/problems/k-closest-points-to-origin/)

## Problem

Return the `k` points closest to `(0, 0)`, in any order. `[[3, 3], [5, -1], [-2, 4]]`, `k = 2` → `[[3, 3], [-2, 4]]`.

## Approach: a heap of the k closest, keyed by negative distance

The heap pattern from 215. `heapq` always pops the smallest item, but here the point to throw away is the **furthest**, so the key is the negative of the distance. Tuples are compared item by item, so the distance goes first.

```python
h = []
for point in points:
    distance = -(point[0] ** 2 + point[1] ** 2)
    heapq.heappush(h, (distance, [point[0], point[1]]))
    if len(h) > k:
        heapq.heappop(h)                  # removes the furthest point
return [coordinates for _, coordinates in h]
```

## Complexity

- **Time:** O(n log k)
- **Space:** O(k)

## What I learned

- **No square root needed.** If one distance is smaller, so is its square, so `x² + y²` orders the points correctly.
- **What `heapq` does:** `heappush` and `heappop` (O(log n)), `h[0]` to peek at the smallest, and `heapify` to turn a list into a heap. I never choose where an item goes; I only choose what the item is, because that's what gets compared.
- **A negative key turns the min-heap into a max-heap**, so push-then-pop removes the furthest point.
- **`x ** 2` is a power; `^` is XOR**, so `3 ^ 2` is 1.
- **`-(…)` needs the brackets**: `-x ** 2 + y ** 2` negates only the first term, because `**` binds tighter than the minus sign.
- **Unpacking in a comprehension**: `[coordinates for _, coordinates in h]` keeps only the point.
- **Ties compare the next item in the tuple**, here the lists, which works for numbers. With something Python can't compare, a tie would raise a `TypeError`, which is why a tie-breaking number is sometimes added.
- **This one was clear from the maths**, so the work was mostly the syntax.
