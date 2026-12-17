# Cirucular Summ of an array 
def circularSum(ar):
    totalSum = 0
    currMaxSum = 0
    currMinSum =0
    minSum = arr[0]
    maxSum = arr[0]
    for i in range(len(arr)):
        currMaxSum = max(currMaxSum + arr[i] , arr[i])
        maxSum = max(maxSum , currMaxSum)
        currMinSum = min(circularMinSum + arr[i] , arr[i])
        minSum = min(MinSum , currMinSUm)

        totalSum += arr[i]
    normalSum = maxSum
    circularSum = totalSum - minSum

    if minSum == totalSum:
        return normalSum
    return max(normal , cicrcularSum)