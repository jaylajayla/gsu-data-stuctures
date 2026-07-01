"""
This program is designed to find the single unique number in each list of the array.
Author: Jayla Lay
"""

arr = [
    [0, 2, -4, 5, 2, 0, -4],
    [3, 3, 3, 3, 6, 6, 7],
    [1, 1, 1, 1, 1, 1, 1, 1, 2],
    [1, 0, 1, 2, 4, 2, 4],
    [3]
]

#Check counts
def find_unique_brute_force(arr):
    result = []
    for sublist in arr:
        for x in sublist:
            if sublist.count(x) == 1:
                result.append(x)
                break
    return result

#O(n) time, O(n) space using a dictionary
def find_unique_ON_ON(arr):
    result = []
    for sublist in arr:
        counts = {}
        for x in sublist:
            if x in counts:
                counts[x] += 1
            else:
                counts[x] = 1
        for x in sublist:
            if counts[x] == 1:
                result.append(x)
                break
    return result

#O(n) time, O(1) space 
def find_unique_ON_O1(arr):
    result = []
    for sublist in arr:
        unique = 0
        for x in sublist:
            unique ^= x
        result.append(unique)
    return result

print(find_unique_brute_force(arr))
print(find_unique_ON_ON(arr))
print(find_unique_ON_O1(arr))