class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reorderList(head: ListNode | None) -> None:
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second_half = slow.next
    slow.next = None
    reversed_second_half = None
    while second_half:
        next_node = second_half.next
        second_half.next = reversed_second_half
        reversed_second_half = second_half
        second_half = next_node
    list1 = head
    list2 = reversed_second_half
    while list2:
        next_node1 = list1.next
        next_node2 = list2.next
        list1.next = list2
        list2.next = next_node1
        list1 = next_node1
        list2 = next_node2
