class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


from typing import Optional


def cloneGraph(node: Optional["Node"]) -> Optional["Node"]:
    copies = {}

    def clone(node: Optional["Node"]) -> Optional["Node"]:
        if node is None:
            return None
        if node in copies:
            return copies[node]
        copies[node] = Node(node.val)
        for neighbour in node.neighbors:
            copies[node].neighbors.append(clone(neighbour))
        return copies[node]

    return clone(node)
