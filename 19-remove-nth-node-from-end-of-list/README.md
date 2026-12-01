# 19. Remove Nth Node From End of List

**Difficulty:** Medium · **Topics:** Linked List, Two Pointers · [Problem on LeetCode](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

## Problem

Remove the `n`-th node from the end of a linked list and return its head, in one pass. `1 → 2 → 3 → 4 → 5`, `n = 2` → `1 → 2 → 3 → 5`.

## Approach: two pointers with a gap of `n`, starting at a dummy node

Both pointers move at the same speed, but `fast` starts `n` steps ahead. When `fast` is on the last node, `slow` is on the node just **before** the one to remove.

```python
dummy = ListNode(0, head)
slow = dummy
fast = dummy
for _ in range(n):
    fast = fast.next
while fast.next:
    slow = slow.next
    fast = fast.next
slow.next = slow.next.next
return dummy.next
```

```
start:          slow=dummy  fast=dummy
fast +2:        slow=dummy  fast=2
move together:  slow=1 fast=3 → slow=2 fast=4 → slow=3 fast=5   (5 has no next: stop)
slow=3, so 4 is skipped → 1 → 2 → 3 → 5
```

## Complexity

- **Time:** O(n), one pass
- **Space:** O(1)

## What I learned

- **The dummy node handles removing the head.** To remove a node you change the `next` of the node before it, and the head has nothing before it, unless you add one. Return `dummy.next`, not `head`, because the head may be the node that was removed. The same trick as 21.
- **Start both pointers at the dummy, not at `head`.** I created the dummy but started the pointers at `head`. Then, for `[1]` with `n = 1`, `fast` stepped off the end, and `fast.next` raised `AttributeError: 'NoneType' object has no attribute 'next'`.
- **`slow.next = slow.next.next` changes the list; `slow = slow.next.next` doesn't.** The variable is a label that moves around the list, and `.next` is the actual link. To change the list, change a link.
- **No `if fast.next:` guard while moving `fast` ahead.** LeetCode guarantees `n` is at most the length, and the guard would have stopped `fast` one step short when the head is the node to remove.
- **The type is `ListNode`**, with `.val` and `.next`, not `TreeNode`.
- **Fast and slow pointers again, at the same speed**: in 876 and 142 the speeds differed; here the gap between them does the work.
