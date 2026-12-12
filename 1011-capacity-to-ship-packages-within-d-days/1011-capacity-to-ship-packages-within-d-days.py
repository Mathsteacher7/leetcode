def shipWithinDays(weights: list[int], days: int) -> int:
    left = max(weights)
    right = sum(weights)
    while left < right:
        days_needed = 1
        load = 0
        mid = (left + right) // 2
        for weight in weights:
            if load + weight > mid:
                days_needed += 1
                load = 0
            load += weight
        if days_needed <= days:
            right = mid
        else:
            left = mid + 1
    return left
