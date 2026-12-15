# python code for rotating an array using juggling algorithm
import math
def rotateArray(arr,d):
    n = len(arr)
    d %= n
    cycles = math.gcd(n,d)
    for i in range(cycles):
        startEle = arr[i]
        currIndex = i
        while True:
            nextIndex = (currIndex + d) % n
            if nextIndex == i:
                break
            arr[currIndex] = arr[nextIndex]
            currIndex = nextIndex
        arr[currIndex] = startEle