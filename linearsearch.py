arr = [2, 5, 7, 10, 14]
target = 10

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

print("Linear search result:", linear_search(arr, target))
