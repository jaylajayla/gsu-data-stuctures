class Node:
    def __init__(self, pid, burst):
        self.pid = pid
        self.burst = burst
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, pid, burst):
        new_node = Node(pid, burst)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
        else:
            curr = self.head
            while curr.next != self.head:
                curr = curr.next
            curr.next = new_node
            new_node.next = self.head

    def remove(self, node):
        if self.head == node and self.head.next == self.head:
            self.head = None
        else:
            curr = self.head
            while curr.next != node:
                curr = curr.next
            curr.next = node.next
            if node == self.head:
                self.head = node.next

    def is_empty(self):
        return self.head is None


def round_robin(processes, quantum):
    cll = CircularLinkedList()
    for pid, burst in processes:
        cll.append(pid, burst)

    time = 0
    curr = cll.head

    print("Starting Round Robin Scheduling:")

    while not cll.is_empty():
        run_time = min(quantum, curr.burst)
        curr.burst -= run_time
        print(f"Time: {time}, Processing PID: {curr.pid}")

        time += run_time

        if curr.burst > 0:
            print(f"Process {curr.pid} now has {curr.burst} units remaining.")
            curr = curr.next
        else:
            print(f"Process {curr.pid} completed.")
            next_node = curr.next
            cll.remove(curr)
            curr = next_node if not cll.is_empty() else None

    print("All processes completed.")

if __name__ == "__main__":
    processes = [(1, 10), (2, 5), (3, 8)]
    quantum = 4
    round_robin(processes, quantum)
