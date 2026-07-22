def binary_search(arr, target, left, right):

    if left > right:
        return -1

    middle = (left + right) // 2

    if arr[middle] == target:
        return middle

    elif target < arr[middle]:
        return binary_search(arr, target, left, middle - 1)

    else:
        return binary_search(arr, target, middle + 1, right)


numbers = [2,5,8,12,16,23,38,45,50]

print(binary_search(numbers, 45, 0, len(numbers)-1))