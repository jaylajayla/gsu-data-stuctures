class DoublyLinkedList:
    def __init__(self):
        self.header = None
        self.trailer = None

    def two__way__traverse(self):
        # forward from header to trailer
        current = self.header
        while current:
            print(current.data, end=" ")
            current = current.next
        print()

        # backward from trailer to header
        current = self.trailer
        while current:
            print(current.data, end=" ")
            current = current.prev
        print()
