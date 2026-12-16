# Python code for finding the maximum sum of the sub arrays using Kadane's algorithm
def maxSumArray(arr):
    res = arr[0]
    maxEnding = arr[0]
    for i in range(1, len(arr)):
        maxEnding = max(maxEnding + arr[i] , arr[i])
        res = max(res , maxEnding)
    return res
arr = [2, 3, -8, 7, -1, 2, 3]
print(maxSumArray(arr))