# python code for the finding the maximim activities of a single person

def maxActivity(start,finish):
    n = len(start)
    ans = 0
    act =[]
    for i in range(n):
        act.append((finish[i], start[i]))
    act.sort()

    last = -1

    for i in range(n):
        if act[i][1] > last:
            ans += 1
            last = act[i][0]
    return ans