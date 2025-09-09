class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insertSorted(head, data):
    newNode = Node(data)
    if not head:
        newNode.next = newNode
        return newNode
    current = head
    if data <= head.data:
        while current.next != head:
            current = current.next
        current.next = newNode
        newNode.next = head
        return newNode
    while current.next != head and current.next.data < data:
        current = current.next
    newNode.next = current.next
    current.next = newNode
    return head
