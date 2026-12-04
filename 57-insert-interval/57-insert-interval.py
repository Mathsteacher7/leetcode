def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    result = []
    start_new_interval, end_new_interval = newInterval
    is_interval_merged = False
    for interval in intervals:
        start, end = interval
        if end < start_new_interval:
            result.append(interval)
        elif start > end_new_interval:
            if not is_interval_merged:
                result.append([start_new_interval, end_new_interval])
                is_interval_merged = True
            result.append(interval)
        else:
            start_new_interval = min(start_new_interval, start)
            end_new_interval = max(end_new_interval, end)
    if not is_interval_merged:
        result.append([start_new_interval, end_new_interval])
    return result
