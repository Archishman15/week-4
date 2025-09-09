class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insertEnd(head, data):
    newNode = Node(data)
    if not head:
        newNode.next = newNode
        return newNode
    temp = head
    while temp.next != head:
        temp = temp.next
    temp.next = newNode
    newNode.next = head
    return head
