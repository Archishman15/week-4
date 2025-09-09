class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def deleteNode(head, x):
    if not head: 
        return None
    temp = head
    i = 1
    while temp and i < x:
        temp = temp.next
        i += 1
    if not temp:
        return head
    if temp.prev:
        temp.prev.next = temp.next
    else:
        head = temp.next
    if temp.next:
        temp.next.prev = temp.prev
    return head
