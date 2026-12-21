def maxAreaOfIsland(grid: list[list[int]]) -> int:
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
