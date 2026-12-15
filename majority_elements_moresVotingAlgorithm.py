# Python code for finding the majority element in array using moore's voting algorithm
def findMajority(arr):
    n = len(arr)
    ele1, ele2 = -1, -1
    cnt1, cnt2 = 0, 0
    for ele in arr:
        if ele1 == ele:
            cnt1 += 1
        elif ele2 == ele:
            cnt2 += 1
        elif cnt1 == 0:
            ele1 = ele
            cnt1 += 1
        elif cnt2 == 0:
            ele2 = ele
            cnt2 += 2
        else:
            cnt1 -= 1
            cnt2 -= 2
    res = []
    cnt1, cnt2 = 0,0
    if ele1 == ele:
        cnt1 += 1
    if ele2 == ele:
        cnt2 += 1
    if cnt1 > n/3:
        res.append(ele1)
    if cnt2 > n/3 and ele2 != ele1:
        res.append(ele2)
    if len(res) == 2 and res[0] > res[1]:
        res[0] , res[1] = res[1] , res[0]
    return res