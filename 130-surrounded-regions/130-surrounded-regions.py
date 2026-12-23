def solve(board: list[list[str]]) -> None:

    def explore(row: int, col: int) -> None:
        if (
            0 <= row < len(board)
            and 0 <= col < len(board[0])
            and board[row][col] == "O"
        ):
            board[row][col] = "S"
            explore(row - 1, col)
            explore(row + 1, col)
            explore(row, col - 1)
            explore(row, col + 1)

    rows = len(board)
    cols = len(board[0])
    for col in range(cols):
        explore(0, col)
        explore(rows - 1, col)
    for row in range(rows):
        explore(row, 0)
        explore(row, cols - 1)

    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == "O":
                board[row][col] = "X"
            elif board[row][col] == "S":
                board[row][col] = "O"
