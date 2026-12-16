# Python code to find the maximum profit using local minima and local maxima

def maxProfit(prices):
    n = len(prices)
    lmin = prices[0]
    lmax = prices[0]
    res = 0
    i = 0
    while i < n - 1:
        while i < n-1 and prices[i] >= prices[i + 1]:
            i += 1
            lmin = prices[i]
        while i < n - 1 and prices[i] <= prices[i+ 1]:
            i += 1
            lmax = prices[i]
            res += (lmax - lmin)
    return res
if __name__ == "__main__":
    prices = [100,180,260,310,40,535,695]
    print(maxProfit(prices))
