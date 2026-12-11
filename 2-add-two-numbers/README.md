# 2. Add Two Numbers

**Difficulty:** Medium · **Topics:** Linked List, Math, Recursion · [Problem on LeetCode](https://leetcode.com/problems/add-two-numbers/)

## Problem

Two numbers are stored as linked lists, one digit per node, ones digit first. Return their sum in the same form. `2 → 4 → 3` + `5 → 6 → 4` → `7 → 0 → 8` (342 + 465 = 807).

## Approach: column addition with a carry

The lists start at the ones column, exactly where column addition starts. Each round adds two digits and the carry, writes down `total % 10`, and carries `total // 10`.

```python
dummy = ListNode()
tail = dummy
carry = 0
while l1 or l2 or carry:
    digit1 = l1.val if l1 else 0
    digit2 = l2.val if l2 else 0
    total = digit1 + digit2 + carry
    tail.next = ListNode(total % 10)
    carry = total // 10
    tail = tail.next
    l1 = l1.next if l1 else None
    l2 = l2.next if l2 else None
return dummy.next
```

## Complexity

- **Time:** O(max(m, n)), one round per column, plus one for a final carry
- **Space:** O(max(m, n)) for the result

## What I learned

- **Why not build the two numbers and add them?** It works in Python, whose integers have no size limit, but the lists can be 100 digits long, which overflows in most other languages. Column addition never builds the full number.
- **Appending a node is two steps:** `tail.next = ListNode(x)` attaches it, `tail = tail.next` moves on. My first version wrote into `tail.val` and then moved `tail` to `None`.
- **A list that has run out is `None`**, so `l1.val` crashes. It contributes a 0 instead, and only moves forward while it has nodes. A conditional expression handles both on one line.
- **`or carry` in the `while`** writes the final 1 when both lists are finished but something is still carried: 9999999 + 9999 → `8 → 9 → 9 → 9 → 0 → 0 → 0 → 1`.
- **Return `dummy.next`**: the dummy's own value isn't part of the answer. The same dummy-node trick as 19 and 21.
