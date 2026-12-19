# 236. Lowest Common Ancestor of a Binary Tree

**Difficulty:** Medium · **Topics:** Tree, Depth-First Search, Binary Tree · [Problem on LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

## Problem

The same question as 235, on an ordinary binary tree: return the deepest node that has both `p` and `q` in its subtree. A node counts as its own descendant.

```
          3
        /   \
       5     1
      / \   / \
     6   2 0   8
        / \
       7   4
```

`p = 5`, `q = 1` → 3; `p = 5`, `q = 4` → 5.

## Approach: ask both subtrees, then decide

Without the BST order, values don't say which way to go, so each node asks both of its subtrees what they found. `find(node)` returns `p` or `q` if `node` is one of them, otherwise whatever its subtrees found.

```python
def find(node: "TreeNode | None") -> "TreeNode | None":
    if not node:
        return None
    if node is p or node is q:
        return node
    left = find(node.left)
    right = find(node.right)
    if left and right:
        return node               # one on each side: this is the split
    return left or right          # pass up whatever was found, or None

return find(root)
```

## Complexity

- **Time:** O(n): in the worst case every node is visited. In 235 the BST order allowed one path down, O(h).
- **Space:** O(h) for the recursion

## What I learned

- **`find(None)` returns `None`, not the parent.** An empty subtree found nothing; the parent is the one making the call, and it sees the `None`.
- **The recursion does the digging.** I first described walking down and checking each node by hand. Each call only checks its own node, asks both sides, and decides what to hand up.
- **Both sides found something → this node is the answer.** Only one side → pass that up unchanged. That covers "one is an ancestor of the other": the call on 5 returns 5 without looking further.
- **`left or right`** gives whichever isn't `None`, or `None` if both are, replacing an `elif` and a final `return`.
- **But not instead of the both-sides check.** When I tidied up, I removed `if left and right: return node` too, and `[3, 5, 1, …]` with `p = 5`, `q = 1` returned 5 instead of 3: the root passed up only its left side's answer.
- **`is` compares nodes as objects**: "the same node", not "equal values".
- **`return None` rather than a bare `return`**, to show that `None` is a real answer: "found nothing".
