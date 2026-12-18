import heapq


def kClosest(points: list[list[int]], k: int) -> list[list[int]]:
    h = []
    for point in points:
        distance = -(point[0] ** 2 + point[1] ** 2)
        heapq.heappush(h, (distance, [point[0], point[1]]))
        if len(h) > k:
            heapq.heappop(h)
    return [coordinates for _, coordinates in h]
