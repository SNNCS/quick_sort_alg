def quick_sort_buggy2(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort_buggy2(left) + [pivot] + quick_sort_buggy2(right)

data = [4, 2, 2, 8, 3, 2, 1]
result = quick_sort_buggy2(data)
print(result)
