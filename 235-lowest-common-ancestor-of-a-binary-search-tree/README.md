# 235. Lowest Common Ancestor of a Binary Search Tree

**Difficulty:** Medium · **Topics:** Tree, Depth-First Search, Binary Search Tree · [Problem on LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)

## Problem

Given a BST and two of its nodes `p` and `q`, return the deepest node that has both in its subtree. A node counts as its own descendant.

```
          6
        /   \
       2     8
      / \   / \
     0   4 7   9
        / \
       3   5
```

`p = 2`, `q = 8` → 6; `p = 2`, `q = 4` → 2; `p = 3`, `q = 5` → 4.

## Approach: walk down until they split

In a BST, values decide location. If both values are smaller than the current node, both nodes are in its left subtree; if both are bigger, the right. The first node where they split, or where one of them is the node itself, is the answer.

```python
node = root
while True:
    if p.val < node.val and q.val < node.val:
        node = node.left
    elif p.val > node.val and q.val > node.val:
        node = node.right
    else:
        return node
```

## Complexity

- **Time:** O(h), one step down per level
- **Space:** O(1), no recursion

## What I learned

- **"Smaller" means the value**, and in a BST the value tells you the side: smaller is always **left**. I first had it the other way round.
- **No need to go back up.** I thought that when `p` and `q` are on different sides, I'd have to climb levels to find their ancestor. But the walk only moves down while they're on the same side, so the first node where they split is already the lowest one above both. Any node below it has only one of them.
- **One `else` covers two cases**: they split here, or one of them is this node.
- **No searching for `p` and `q`**: comparing values is enough.
- **A copied line kept its `<`** in the `elif`, so "both bigger" fell through to the `else`. I'd looked at it before copying and still missed it.
- **A "dummy" node is an extra node we create**, as in 19 and 21. Here it's just the current node, so `node` is the clearer name.
