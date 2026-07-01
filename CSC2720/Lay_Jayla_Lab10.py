import heapq

class DataStream:
    def __init__(self):
        #Larger half
        self.max_heap = []
        #Smaller half
        self.min_heap = []

    def add(self, num):
        if not self.max_heap or num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)

        #Rebalance 
        if len(self.max_heap) > len(self.min_heap) + 1:
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)
        elif len(self.min_heap) > len(self.max_heap):
            val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -val)

    def get_median(self):
        #Return current median
        if len(self.max_heap) == len(self.min_heap):
            return (-self.max_heap[0] + self.min_heap[0]) / 2
        else:
            return -self.max_heap[0]

#Driver Code
stream = DataStream()
nums = [4, 1, 3, 9, 2, 11, 14, 5]
medians = []
for n in nums:
    stream.add(n)
    medians.append(str(stream.get_median()))

print(", ".join(medians))