class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def getLength(head):
    l = 0
    while head:
        l += 1
        head = head.next
    return l

def getIntersectionNode(head1, head2):
    len1, len2 = getLength(head1), getLength(head2)
    if len1 > len2:
        for _ in range(len1 - len2):
            head1 = head1.next
    else:
        for _ in range(len2 - len1):
            head2 = head2.next
    while head1 and head2:
        if head1 == head2:
            return head1
        head1 = head1.next
        head2 = head2.next
    return None
