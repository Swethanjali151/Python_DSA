#Python code to find the H index 
def hIndex(arr):
    n = len(arr)
    idx = 0
    arr.sort(reverse = True)
    while idx < n and arr[idx] > idx:
        idx += 1
    return idx