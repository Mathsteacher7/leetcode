# 994. Rotting Oranges

**Difficulty:** Medium · **Topics:** Array, Breadth-First Search, Matrix · [Problem on LeetCode](https://leetcode.com/problems/rotting-oranges/)

## Problem

In a grid, `0` is empty, `1` a fresh orange and `2` a rotten one. Every minute, every rotten orange rots the fresh oranges directly next to it. Return the minutes until no fresh orange is left, or `-1` if one can never be reached.

## Approach: multi-source BFS, one level per minute

1. Scan the grid once: put **every** rotten orange in the queue, and count the fresh ones.
2. BFS level by level, as in 102: one level is one minute. Each fresh neighbour that rots is marked `2` straight away, counted down, and queued for the next minute.
3. If the fresh count reaches 0, return the minutes; otherwise `-1`.

```python
minutes = 0
fresh_oranges = 0
queue = deque()
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == 2:
            queue.append((row, col))
        elif grid[row][col] == 1:
            fresh_oranges += 1
while queue and fresh_oranges:
    for _ in range(len(queue)):
        row, col = queue.popleft()
        for row_step, col_step in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row = row + row_step
            new_col = col + col_step
            if (
                0 <= new_row < len(grid)
                and 0 <= new_col < len(grid[0])
                and grid[new_row][new_col] == 1
            ):
                grid[new_row][new_col] = 2
                fresh_oranges -= 1
                queue.append((new_row, new_col))
    minutes += 1
return minutes if fresh_oranges == 0 else -1
```

## Complexity

- **Time:** O(m · n): every cell enters the queue at most once
- **Space:** O(m · n) for the queue in the worst case. It also changes `grid` in place, worth saying in an interview, or copying the grid first.

## What I learned

- **All rotten oranges start in the queue, not just the first.** They spread at the same time. Starting from one, `[[2, 1, 1, 1, 2]]` would take 4 minutes instead of 2.
- **A fresh count is simpler than checking the grid again at the end**: count the `1`s in the first scan, subtract one as each rots, and check for 0.
- **`range(len(queue))` covers exactly one minute.** It's worked out when the `for` starts, so oranges that rot during the minute wait for the next pass of the `while`. Without that loop, my `minutes` went up once per orange instead of once per minute.
- **`while queue and fresh_oranges:`** stops as soon as the last fresh orange rots, so no extra empty minute is counted. `0` and an empty `deque` are both falsy, as in JavaScript.
- **Bounds need both ends and the right length**: `0 <= new_row < len(grid)` and `0 <= new_col < len(grid[0])`. `len(grid)` is the number of rows; a negative index doesn't crash, it wraps to the other side, the bug from 238.
- **Only fresh oranges rot.** Without the `== 1` check, empty cells and rotten oranges were "rotted" too, and the count went wrong.
- **Mark a cell `2` when it's queued**, so another rotten neighbour in the same minute can't queue it again.
- **A list of direction offsets** replaces four `if` blocks.
- **The queue holds positions as tuples**, `(row, col)`, not the values.
