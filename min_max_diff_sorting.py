# Python code for finding the difference betweeen maximum and minimum element in array using sorting
def minDiff(arr,k):
    n = len(arr)
    arr.sort()
    res = arr[n-1] - arr[0]
    for i in range(1, len(arr)):
        if arr[i] - k < 0:
            continue
        minH = min(arr[0] + k, arr[i] - k)
        maxH = max(arr[i - 1] + k, arr[n - 1] - k)
        res = min(res, maxH - minH)
    return res
if __name__ == "__main__":
    k = 6
    arr = [12, 6, 4, 15, 17, 10]
    ans = minDiff(arr, k)
    print(ans)