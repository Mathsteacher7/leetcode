# 133. Clone Graph

**Difficulty:** Medium · **Topics:** Hash Table, Depth-First Search, Breadth-First Search, Graph · [Problem on LeetCode](https://leetcode.com/problems/clone-graph/)

## Problem

Given one node of a connected, undirected graph, where each node has a `val` and a list of `neighbors`, return a deep copy of the whole graph: new nodes with the same values and the same connections, and none of the original nodes in it.

## Approach: DFS with a dict from original node to its copy

```python
copies = {}

def clone(node: Optional["Node"]) -> Optional["Node"]:
    if node is None:
        return None
    if node in copies:
        return copies[node]                      # already copied: reuse it
    copies[node] = Node(node.val)                # store it before visiting neighbours
    for neighbour in node.neighbors:
        copies[node].neighbors.append(clone(neighbour))
    return copies[node]

return clone(node)
```

`clone(node)` returns the copy of `node`, either the existing one or a freshly built one.

## Complexity

- **Time:** O(V + E): each node is copied once, and each neighbour entry is followed once
- **Space:** O(V) for the dict and the recursion

## What I learned

- **Copying naively never finishes.** Every edge goes both ways, so following neighbours goes 1 → 2 → 1 → 2 … forever, a `RecursionError`. It isn't a linked list; it's a loop.
- **The dict breaks the loop**, as long as the copy goes in **before** the recursive calls. Then any path that comes back to a node finds its copy and stops.
- **Return the copy, never the original.** I returned `node` in the "already copied" case, which put an original node into the copy.
- **Any object can be a dict key**, including a node: `copies[node] = Node(node.val)`.
- **The returned copy has to be appended to the new node's `neighbors`.** My first loop called `clone` and threw the result away, and I'd written `clone(node.neighbour)` instead of `clone(neighbour)`.
- **The outer function calls `clone(node)` and returns what it returns.** Returning `copies[node]` without calling `clone` gave a `KeyError`, because the dict was still empty.
- **The empty graph:** `node` can be `None`, and `None.val` fails, so `None` is checked first.
- **This one needed seeing.** I built a debugger with Claude showing the original graph and the copy side by side, the copy growing one node and one neighbour link at a time, the paused calls, and the moment the dict stops the loop.

## Alternative

BFS with a queue works too: copy the start node, then for each node taken from the queue, copy any neighbour not yet in the dict, queue it, and link the copies.
