def partition_lomuto(arr, left, right, key):
    pivot = arr[right]  # pivot is the last element
    i = left - 1
    for j in range(left, right):
        if key(arr[j]) <= key(pivot):
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[right] = arr[right], arr[i + 1]
    return i + 1

def quick_kth(arr, left, right, k, key=lambda x: x):
    """
    Find the k-th smallest element in arr[left..right] according to key function.
    k is 0-based index: k=0 returns the smallest element.
    """
    if left == right:
        return arr[left]
    
    # Partition the array
    pi = partition_lomuto(arr, left, right, key)
    
    # Check the position of pivot
    if k == pi:
        return arr[pi]
    elif k < pi:
        return quick_kth(arr, left, pi - 1, k, key)
    else:
        return quick_kth(arr, pi + 1, right, k, key)

# Example usage:
arr = [7, 2, 5, 3, 9, 1]
k = 3  # Find 4th smallest element (0-based index)
result = quick_kth(arr, 0, len(arr)-1, k)
print("The", k+1, "th smallest element is:", result)

# With key function example:
arr_tuples = [(7, 10), (2, 5), (5, 20), (3, 15)]
k = 1  # Find 2nd smallest according to second item in tuple
result = quick_kth(arr_tuples, 0, len(arr_tuples)-1, k, key=lambda x: x[0])
print("The", k+1, "th smallest tuple by second element is:", result)
