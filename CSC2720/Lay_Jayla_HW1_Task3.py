class Node:
    def __init__(self, value):
        self.val = value
        self.next = None

def insert_into_circular_list(head, insertVal):
    new_node = Node(insertVal)

    #Case 1: empty list
    if head is None:
        new_node.next = new_node
        return new_node

    curr = head
    while True:
        next_node = curr.next

        #Case 2: insert between two nodes
        if curr.val <= insertVal <= next_node.val:
            break

        #Case 3: insert at "rotation point"
        if curr.val > next_node.val:
            if insertVal >= curr.val or insertVal <= next_node.val:
                break

        curr = curr.next
        #Case 4: full circle, all nodes same value
        if curr == head:
            break

    new_node.next = curr.next
    curr.next = new_node
    return head


if __name__ == "__main__":
    #Build circular list
    head = Node(3)
    n2 = Node(4)
    n3 = Node(1)
    head.next = n2
    n2.next = n3
    n3.next = head

    head = insert_into_circular_list(head, 2)

    output = []
    curr = head
    while True:
        output.append(curr.val)
        curr = curr.next
        if curr == head:
            break
    print(output)  # [3, 4, 1, 2]
