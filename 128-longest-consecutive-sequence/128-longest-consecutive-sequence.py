def longestConsecutive(nums: list[int]) -> int:
    nums_as_set = set(nums)
    sequence_length = 0
    for num in nums_as_set:
        if num - 1 in nums_as_set:
            continue
        start = num
        end = num
        while end + 1 in nums_as_set:
            end += 1
        sequence_length = max(sequence_length, end - start + 1)
    return sequence_length
