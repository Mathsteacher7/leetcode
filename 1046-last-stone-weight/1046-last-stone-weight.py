import heapq


def lastStoneWeight(stones: list[int]) -> int:
    heap = [-w for w in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        first = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if first == second:
            continue
        else:
            heapq.heappush(heap, second - first)

    return -heap[0] if heap else 0
