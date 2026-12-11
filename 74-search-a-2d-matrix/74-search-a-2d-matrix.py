def searchMatrix(matrix: list[list[int]], target: int) -> bool:
    top = 0
    bottom = len(matrix) - 1
    mid_row = None
    while bottom >= top:
        mid_row = (top + bottom) // 2
        if matrix[mid_row][0] < target:
            top = mid_row + 1
        elif matrix[mid_row][0] > target:
            bottom = mid_row - 1
        else:
            return True
    if bottom < 0:
        return False
    left = 0
    right = len(matrix[bottom]) - 1
    while right >= left:
        mid_col = (left + right) // 2
        if matrix[bottom][mid_col] < target:
            left = mid_col + 1
        elif matrix[bottom][mid_col] > target:
            right = mid_col - 1
        else:
            return True
    return False
