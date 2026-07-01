class TwoStack:
    def __init__(self, n):
        self.stack = [None] * n
        self.left_top = -1
        self.right_top = n

    def push_left(self, item):
        self.left_top += 1
        self.stack[self.left_top] = item

    def push_right(self, item):
        self.right_top -= 1
        self.stack[self.right_top] = item

    def pop_left(self):
        item = self.stack[self.left_top]
        self.left_top -= 1
        return item

    def pop_right(self):
        item = self.stack[self.right_top]
        self.right_top += 1
        return item

    def len_left(self):
        return self.left_top + 1

    def len_right(self):
        return len(self.stack) - self.right_top

    def transfer_to_left(self, n):
        for x in range(n):
            self.push_left(self.pop_right())

    def transfer_to_right(self, n):
        for x in range(n):
            self.push_right(self.pop_left())

# tiny test with letters
ts = TwoStack(6)

ts.push_left("a")
ts.push_left("b")
ts.push_right("x")
ts.push_right("y")

print("Left pop:", ts.pop_left())     
print("Right pop:", ts.pop_right())  
print("Left size:", ts.len_left())    
print("Right size:", ts.len_right())  
print("Stack list:", ts.stack)       
