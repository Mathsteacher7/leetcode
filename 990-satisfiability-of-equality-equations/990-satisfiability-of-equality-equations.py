def equationsPossible(equations: list[str]) -> bool:
    parent = list(range(26))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for eq in equations:
        if eq[1] == "=":
            a = ord(eq[0]) - ord("a")
            b = ord(eq[3]) - ord("a")
            parent[find(a)] = find(b)
    for eq in equations:
        if eq[1] == "!":
            a = ord(eq[0]) - ord("a")
            b = ord(eq[3]) - ord("a")
            if find(a) == find(b):
                return False
    return True
