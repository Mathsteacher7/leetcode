# 143. Reorder List

**Difficulty:** Medium · **Topics:** Linked List, Two Pointers, Stack, Recursion · [Problem on LeetCode](https://leetcode.com/problems/reorder-list/)

## Problem

Reorder `L0 → L1 → … → Ln` in place to `L0 → Ln → L1 → Ln-1 → L2 → …`, by rewiring nodes, not changing values. `1 → 2 → 3 → 4 → 5` → `1 → 5 → 2 → 4 → 3`.

## Approach: three problems I'd already solved, one after another

1. **Find the middle** (876), and cut the list in two.
2. **Reverse the second half** (206), so "taking from the back" becomes "taking from the front".
3. **Weave the two halves**, one node from each in turn: a merge like 21, but by position instead of by value.

```python
# 1. find the middle, then cut
slow = head
fast = head.next
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
second_half = slow.next
slow.next = None

# 2. reverse the second half
reversed_second_half = None
while second_half:
    next_node = second_half.next
    second_half.next = reversed_second_half
    reversed_second_half = second_half
    second_half = next_node

# 3. weave
list1 = head
list2 = reversed_second_half
while list2:
    next_node1 = list1.next
    next_node2 = list2.next
    list1.next = list2
    list2.next = next_node1
    list1 = next_node1
    list2 = next_node2
```

For `1 → 2 → 3 → 4 → 5`: front `1 → 2 → 3`, back `4 → 5` reversed to `5 → 4`, woven into `1 → 5 → 2 → 4 → 3`.

## Complexity

- **Time:** O(n), three passes
- **Space:** O(1)

## What I learned

- **Cut the halves apart.** Without `slow.next = None`, the front half still pointed into the back half, and the two shared nodes.
- **Starting `fast` at `head.next`** makes `slow` stop on the last node of the front half, which is where the cut has to happen. Starting at `head`, it stops one node later, on the first node of the back half.
- **My first weave was a copy of the reverse loop.** It saved only one `next`, pointed `list2` back at `list1`, and moved `list1` onto `list2`, so the nodes formed a circle and the next walk never ended. A weave rewires both nodes and moves both pointers, saving both links first.
- **`while list2:` is enough**: the front half is the same length as the back half or one longer, so the back runs out first.
- **Shorter versions exist.** Helper functions (`find_middle`, `reverse`, `merge`) would make it read better. A one-line tuple assignment can do the weave. Putting the nodes in a Python list and using two indexes, as in 125, halves the code but needs O(n) space. I kept the three steps: they're the standard O(1)-space answer.
- **Spaced repetition working:** 876, 206 and 21 came back without looking any of them up.
