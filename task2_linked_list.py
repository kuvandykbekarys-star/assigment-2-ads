class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def middleNode(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

node3 = ListNode(3)
node2 = ListNode(2, node3)
node1 = ListNode(1, node2)
result = middleNode(node1)
print(result.val)