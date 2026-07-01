class DoublyNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def findLength(node):
    if node is None:
        return 0

    # count backwards
    count = 1
    curr = node.prev
    while curr:
        count += 1
        curr = curr.prev

    # count forwards
    curr = node.next
    while curr:
        count += 1
        curr = curr.next

    return count

# Example
n1 = DoublyNode(10)
n2 = DoublyNode(20)
n3 = DoublyNode(30)
n4 = DoublyNode(40)

# connect nodes
n1.next = n2
n2.prev, n2.next = n1, n3
n3.prev, n3.next = n2, n4
n4.prev = n3

# start from middle node (n3)
print(findLength(n3))  