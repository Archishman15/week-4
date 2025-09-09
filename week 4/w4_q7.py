class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def isCircular(head):
    if not head:
        return True
    temp = head.next
    while temp and temp != head:
        temp = temp.next
    return temp == head
