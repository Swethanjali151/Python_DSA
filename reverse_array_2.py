# python code for reverse an array using 2 poniters method 2


def reverseArray(arr):
    n = len(arr)

    for i in range(n // 2):
        temp = arr[i]
        arr[i] = arr[n-i-1]
        arr[n-i-1] = temp

        
if __name__ == "__main__":
    arr = [1,4,6,3,7,2,8]
    reverseArray(arr)
    for i in range(len(arr)):
        print(arr[i] , end = " ")