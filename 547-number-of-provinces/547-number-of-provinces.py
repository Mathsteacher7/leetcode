def findCircleNum(isConnected: list[list[int]]) -> int:
    visited = set()

    def explore(city: int) -> None:
        visited.add(city)
        for neighbour in range(len(isConnected)):
            if isConnected[city][neighbour] == 1 and neighbour not in visited:
                explore(neighbour)

    count = 0
    for city in range(len(isConnected)):
        if city not in visited:
            count += 1
            explore(city)
    return count
