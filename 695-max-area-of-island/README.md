# 695. Max Area of Island

**Difficulty:** Medium · **Topics:** Array, Depth-First Search, Breadth-First Search, Matrix · [Problem on LeetCode](https://leetcode.com/problems/max-area-of-island/)

## Problem

In a grid of `0`s (water) and `1`s (land), return the area of the largest island, or 0 if there's none.

## Approach: 200, with a DFS that returns the size

The outer loop is the same as in 200: an unvisited land cell is the start of a new island. The DFS now returns how many cells it explored: 0 for water, the edge or a visited cell; otherwise 1 for this cell plus what the four directions found.

```python
visited = set()
biggest_island_area = 0

def explore(row: int, col: int) -> int:
    if (
        0 <= row < len(grid)
        and 0 <= col < len(grid[0])
        and grid[row][col] == 1
        and (row, col) not in visited
    ):
        visited.add((row, col))
        return (
            1
            + explore(row - 1, col)
            + explore(row + 1, col)
            + explore(row, col - 1)
            + explore(row, col + 1)
        )
    return 0

for row in range(len(grid)):
    for col in range(len(grid[row])):
        if (row, col) not in visited and grid[row][col] == 1:
            area = explore(row, col)
            biggest_island_area = max(biggest_island_area, area)
return biggest_island_area
```

## Complexity

- **Time:** O(m · n), every cell visited once
- **Space:** O(m · n) for `visited` and the recursion in the worst case

## What I learned

- **200 counted islands, not cells**, and each island only once, because `explore` marks the whole island as visited before the outer loop reaches its other cells.
- **No counter to reset.** A new island is simply where the outer loop finds an unvisited land cell, and each call to `explore` from there returns that island's size.
- **Use what the recursive calls return.** My first version called all four directions and then returned 0, so every island measured 0. The same point as 98 and 236.
- **The grid holds numbers here** (`== 1`), not the strings of 200.
- **The same shape as 543's height**: each call returns a value built from its neighbours' answers.
