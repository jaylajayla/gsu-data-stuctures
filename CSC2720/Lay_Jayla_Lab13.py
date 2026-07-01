def counting_sort(arr):
    MIN = min(arr)
    MAX = max(arr)

    count = [0] * (MAX - MIN + 1)

    for num in arr:
        count[num - MIN] += 1

    i = 0
    for val in range(MIN, MAX + 1):
        while count[val - MIN] > 0:
            arr[i] = val
            i += 1
            count[val - MIN] -= 1

    return arr
