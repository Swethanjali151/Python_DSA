# Python program to push all zeros to end of array in a single traversal

def pushZerosToEndInOneTraversal(arr):
    count = 0
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[i],arr[count] = arr[count],arr[i]
            count += 1
if __name__ == "__main__":
    arr = [1,2,0,4,3,0,5,0]
    pushZerosToEndInOneTraversal(arr)
    for num in arr:
        print(num,end = " ")