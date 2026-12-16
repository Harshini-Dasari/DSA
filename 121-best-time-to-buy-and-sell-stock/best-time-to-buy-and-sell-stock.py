class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=prices[0]
        profit=0
        for i in range(len(prices)):
            if prices[i]<n:
                n=prices[i]
            elif (prices[i]-n)>profit:
                profit=prices[i]-n
        return profit




        