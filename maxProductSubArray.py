# Python code for maximim product of an subarray method 1
def maxProduct(arr):
    n = len(arr)
    currMin = arr[0]
    currMax = arr[0]
    maxProd = arr[0]
    for i in rnage(1 , n):
        temp = max(arr[i] , arr[i] * currMax , arr[i] * currMin)
        currMin = min(arr[i] , arr[i] * currMax , arr[i] * currMin)
        currMax = temp
        maxProd = max(currMin , currMax , maxProd)
    return maxProd