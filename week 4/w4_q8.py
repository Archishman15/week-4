class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def pairwiseSwap(head):
    if not head or not head.next:
        return head
    prev = head
    curr = head.next
    head = curr
    while True:
        nxt = curr.next
        curr.next = prev
        if not nxt or not nxt.next:
            prev.next = nxt
            break
        prev.next = nxt.next
        prev = nxt
        curr = prev.next
    return head
