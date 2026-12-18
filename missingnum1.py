# Python code for find missing number

def missNUmber(arr):
    n = len(arr)
    res = 1
    for num in arr:
        if num == res:
            res += 1
        elif num > res:
            break
    return res