def print_subsets(arr, current=None, i=0):
    if current is None:
        current = []
    
    #Base Case
    if i == len(arr):
        print(current)
        return

    #include arr[i]
    print_subsets(arr, current + [arr[i]], i + 1)

    #exclude arr[i]
    print_subsets(arr, current, i + 1)


#Test
print("Subsets of [1, 2, 3]:")
print_subsets([1, 2, 3])
