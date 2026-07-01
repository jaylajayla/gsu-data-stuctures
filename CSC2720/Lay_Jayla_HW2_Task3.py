import math

class Percentile75Monitor:
    def __init__(self):
        self.nums = []

    def add(self, num):
        self.nums.append(num)       #add number
        self.nums.sort()            #sort list after each addition

    def get_75th(self):
        if not self.nums:
            return None
        n = len(self.nums)
        index = math.ceil(0.75 * n) - 1
        return self.nums[index]

#Case 1 
case1 = [7, 12, 15, 18, 23, 27, 31, 34, 39, 42, 46, 51, 55, 61, 66, 70, 74, 82, 89, 95]
monitor1 = Percentile75Monitor()
for num in case1:
    monitor1.add(num)
print(monitor1.get_75th())  

#Case 2 
case2 = [7, 12, 15, 18, 23, 27, 31, 34, 39, 42, 46, 51, 55, 61, 66, 70, 74, 82, 89, 95, 100]
monitor2 = Percentile75Monitor()
for num in case2:
    monitor2.add(num)
print(monitor2.get_75th()) 