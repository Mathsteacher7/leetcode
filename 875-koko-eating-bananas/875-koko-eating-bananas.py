def minEatingSpeed(piles: list[int], h: int) -> int:
    right = max(piles)
    left = 1
    while left < right:
        total_hours = 0
        k = (right + left) // 2
        for p in piles:
            total_hours += (p + k - 1) // k
        if total_hours <= h:
            right = k
        else:
            left = k + 1

    return right
