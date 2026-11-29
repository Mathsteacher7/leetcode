def lengthOfLIS(nums: list[int]) -> int:
    best = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                best[i] = max(best[j] + 1, best[i])

    return max(best)
