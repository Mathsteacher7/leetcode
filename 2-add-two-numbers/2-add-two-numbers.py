class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def addTwoNumbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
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
