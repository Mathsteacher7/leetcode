def mySqrt(x: int) -> int:
    right = x
    left = 0
    while left <= right:
        mid = (right + left) // 2
        if mid * mid <= x:
            left = mid + 1
        else:
            right = mid - 1
    return right
