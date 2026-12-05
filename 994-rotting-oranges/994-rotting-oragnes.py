from collections import deque


def orangesRotting(grid: list[list[int]]) -> int:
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
