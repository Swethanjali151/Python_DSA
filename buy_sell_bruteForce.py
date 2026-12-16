# Python code for Buy and sell stock problem using brute force approach
def maxProfit(price,start,end):
    res = 0
    for i in range(start,end):
        for j in range(i + 1, end + 1):
            if price[j] > price[i]:
                curr = (price[j] - price[i]) + maxProfit(price,start,i - 1) + maxprofit(price,j + 1, end)
                res = max(res,curr)
    return res
def maximimProfit(prices):
    return maxProfit(prices, 0 , len(prices) -1)