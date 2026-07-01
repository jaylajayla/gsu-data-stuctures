def next_greater_element(arr):
    n = len(arr)
    result = [-1] * n  
    stack = []  

    for i in range(n):
        #Checks if current number is greater
        while stack and arr[i] > arr[stack[-1]]:
            index = stack.pop()
            result[index] = arr[i]
        stack.append(i)

    return result


if __name__ == "__main__":
    numbers = [2, 1, 4, 3]
    answer = next_greater_element(numbers)
    print(answer)  
