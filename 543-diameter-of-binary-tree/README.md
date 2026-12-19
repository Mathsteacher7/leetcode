# 543. Diameter of Binary Tree

**Difficulty:** Easy · **Topics:** Tree, Depth-First Search, Binary Tree · [Problem on LeetCode](https://leetcode.com/problems/diameter-of-binary-tree/)

## Problem

Return the number of edges on the longest path between any two nodes. The path doesn't have to pass through the root.

```
        1
       / \
      2   3
     / \
    4   5
```

→ 3 (4 → 2 → 1 → 3)

## Approach: return the height, keep the best path on the side

Every path bends at one highest node. A path bending at a node can be as long as its left height plus its right height. So each call does two jobs:

- **returns its height** to its parent, which needs it for its own height (as in 104)
- **updates the best path**, kept outside the function, which no parent needs

```python
best = 0

def height(node):
    nonlocal best
    if not node:
        return 0
    left = height(node.left)
    right = height(node.right)
    best = max(best, left + right)          # the path bending here, in edges
    return 1 + max(left, right)             # this subtree's height

height(root)
return best
```

## Complexity

- **Time:** O(n), each node visited once
- **Space:** O(h) for the recursion

## What I learned

- **Two values, two places.** The height goes up through `return`; the longest path stays in `best`, updated with `nonlocal`, like the counter in the 230 follow-up.
- **The height of `None` is 0, and that isn't a special case.** It makes a leaf's height 1, and `left + right` counts the edges of the path bending at a node.
- **A helper function is a `def`**, not Python's `lambda`, which can only hold one expression. (I meant "lambda" in the maths sense of a function.)
- **Don't mix the two values.** My first version set `best` to the larger height and returned `1 + best`, so `best` was neither the path nor the height.
- **Keep the larger, don't overwrite.** With `best = left + right`, every node replaced `best`, and the root, the last to finish, won. A test whose longest path bends deep in the tree failed. `max(best, left + right)` remembers it.
- **The outer function ignores the height `height(root)` returns.** It calls it only for what it does to `best`.
