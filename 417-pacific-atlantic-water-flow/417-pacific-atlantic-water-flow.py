def pacificAtlantic(heights: list[list[int]]) -> list[list[int]]:
    pacific, atlantic = set(), set()

    def explore(row: int, col: int, ocean: set, previous_height: int) -> None:
        if (
            0 <= row < len(heights)
            and 0 <= col < len(heights[0])
            and heights[row][col] >= previous_height
            and (row, col) not in ocean
        ):
            ocean.add((row, col))
            explore(row - 1, col, ocean, heights[row][col])
            explore(row + 1, col, ocean, heights[row][col])
            explore(row, col - 1, ocean, heights[row][col])
            explore(row, col + 1, ocean, heights[row][col])

    rows = len(heights)
    cols = len(heights[0])
    for col in range(cols):
        explore(0, col, pacific, heights[0][col])
        explore(rows - 1, col, atlantic, heights[rows - 1][col])
    for row in range(rows):
        explore(row, 0, pacific, heights[row][0])
        explore(row, cols - 1, atlantic, heights[row][cols - 1])
    return [[row, col] for row, col in pacific & atlantic]
