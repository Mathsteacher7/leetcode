def searchMatrix(matrix: list[list[int]], target: int) -> bool:
    m = len(matrix)
    n = len(matrix[0])
    left, right = 0, m * n - 1
    while right >= left:
        mid = (left + right) // 2
        value = matrix[mid // n][mid % n]
        if value < target:
            left = mid + 1
        elif value > target:
            right = mid - 1
        else:
            return True
    return False
