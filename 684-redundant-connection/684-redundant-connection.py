def findRedundantConnection(edges: list[list[int]]) -> list[int]:
    n = len(edges)
    graph = {node: [] for node in range(1, n + 1)}

    def can_reach(start: int, target: int, visited: set) -> bool:
        if start == target:
            return True
        visited.add(start)
        for neighbour in graph[start]:
            if neighbour not in visited and can_reach(neighbour, target, visited):
                return True
        return False

    for a, b in edges:
        if can_reach(a, b, set()):
            return [a, b]
        graph[a].append(b)
        graph[b].append(a)
