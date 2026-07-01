# Node structure
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Concatenate two lists, shorter one first
def concatenate(h1, len1, h2, len2):
    if not h1: return h2
    if not h2: return h1
    if len1 < len2:
        first, second = h1, h2
    else:
        first, second = h2, h1
    curr = first
    while curr.next:
        curr = curr.next
    curr.next = second
    return first

# Print list nodes
def print_list(head):
    curr = head
    while curr:
        print(curr.data, end=" → " if curr.next else "")
        curr = curr.next
    print()

# Create linked list from Python list
def create_linked_list(arr):
    if not arr: return None
    head = Node(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = Node(val)
        curr = curr.next
    return head

# Driver code with test cases
if __name__ == "__main__":
    # Case 1
    print("Case #1:")
    l1 = create_linked_list([3, 4, 5])
    l2 = create_linked_list([1, 2])
    print("List1:", end=" "); print_list(l1)
    print("List2:", end=" "); print_list(l2)
    res = concatenate(l1, 3, l2, 2)
    print("Result:", end=" "); print_list(res)
    print()

    # Case 2 (rebuild lists)
    print("Case #2:")
    l1 = create_linked_list([4, 5])
    l2 = create_linked_list([1, 2, 3])
    print("List1:", end=" "); print_list(l1)
    print("List2:", end=" "); print_list(l2)
    res = concatenate(l1, 2, l2, 3)
    print("Result:", end=" "); print_list(res)